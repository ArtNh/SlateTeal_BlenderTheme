bl_info = {
    "name": "Liquid Glass · 节点栅格线",
    "version": (1, 4, 0),
    "blender": (4, 5, 0),
    "category": "Node",
}

import math
import bpy
import gpu
from mathutils import Matrix
from gpu_extras.batch import batch_for_shader

_handle = None
_SUBDIVISION = 5.0  # 原生点阵每一级间距放大 5 倍


def _pixel_ortho(width, height):
    """显式设定像素坐标矩阵，避免不同版本回调矩阵不一致导致错位。"""
    return Matrix(((2.0 / width, 0.0, 0.0, -1.0),
                   (0.0, 2.0 / height, 0.0, -1.0),
                   (0.0, 0.0, 1.0, 0.0),
                   (0.0, 0.0, 0.0, 1.0)))


def _levels(context, zoom, min_step):
    """复刻原生点阵的层级与淡出，保证线条与点阵完全同步。"""
    count = context.preferences.themes[0].node_editor.grid_levels
    pixel = context.preferences.system.pixel_size or 1.0
    min_point = 2.0 * pixel
    max_point = 1.5 * min_point

    view_level = math.log(min_step / zoom, _SUBDIVISION)
    largest = int(view_level)

    levels = []
    for offset in range(count + 1):
        level = largest - offset
        if level < 0:
            break
        scale = _SUBDIVISION ** level
        step = min_step * scale
        # 与原生一致：点尺寸被钳制后，用 alpha 补偿亮度
        precise = min_point * scale * zoom
        draw = min(max(precise, min_point), max_point)
        alpha = min(1.0, (precise / draw) ** 2)
        if alpha < 0.25:
            break
        levels.append((step, alpha))
    return levels


def _draw():
    context = bpy.context
    theme = context.preferences.themes[0].node_editor
    if not theme.grid_levels:
        return
    region = context.region
    if region.width <= 0 or region.height <= 0:
        return

    x0, y0 = region.view2d.region_to_view(0, 0)
    x1, y1 = region.view2d.region_to_view(region.width, region.height)
    if x1 <= x0 or y1 <= y0:
        return

    # 与 NODE_GRID_STEP_SIZE 一致：20 * UI_SCALE_FAC，UI_SCALE_FAC = dpi / 72
    dpi = context.preferences.system.dpi or 72.0
    min_step = 20.0 * (dpi / 72.0)
    if min_step <= 0.0:
        return

    zoom = (region.width + 1) / (x1 - x0)
    levels = _levels(context, zoom, min_step)
    if not levels:
        return

    width = region.width
    height = region.height
    r, g, b = theme.grid
    shader = gpu.shader.from_builtin('UNIFORM_COLOR')
    shader.bind()
    blend = gpu.state.blend_get()
    gpu.state.blend_set('ALPHA')
    gpu.matrix.push()
    gpu.matrix.load_projection_matrix(_pixel_ortho(width, height))
    gpu.matrix.load_matrix(Matrix.Identity(4))

    for step, alpha in levels:
        segments = []
        i = math.ceil(x0 / step)
        while i * step <= x1:
            px = (i * step - x0) * zoom
            segments.extend(((px, 0.0, 0.0), (px, height, 0.0)))
            i += 1
        j = math.ceil(y0 / step)
        while j * step <= y1:
            py = (j * step - y0) * zoom
            segments.extend(((0.0, py, 0.0), (width, py, 0.0)))
            j += 1
        if not segments:
            continue
        batch = batch_for_shader(shader, 'LINES', {'pos': segments})
        shader.uniform_float('color', (r, g, b, alpha))
        batch.draw(shader)

    gpu.matrix.pop()
    gpu.state.blend_set(blend)


def _refresh():
    for window in bpy.context.window_manager.windows:
        for area in window.screen.areas:
            if area.type == 'NODE_EDITOR':
                area.tag_redraw()


def register():
    global _handle
    _handle = bpy.types.SpaceNodeEditor.draw_handler_add(_draw, (), 'WINDOW', 'PRE_VIEW')
    _refresh()


def unregister():
    global _handle
    bpy.types.SpaceNodeEditor.draw_handler_remove(_handle, 'WINDOW')
    _handle = None
    _refresh()
