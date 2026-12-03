from typing import Any

import bpy, re, time, math, bmesh
from bpy.props import *
from bpy.types import UILayout
from mathutils import *
from .node_arrangements import *
from . import lib, layer_common, mask_common, ImageAtlas, UDIM, vector_displacement_lib, vector_displacement, BaseOperator
from .common import get_active_ypaint_node

def is_mesh(self, obj):
    return obj.type == 'MESH'

class YBakeProjectObject(bpy.types.PropertyGroup):
    object: PointerProperty(
        type = bpy.types.Object,
        poll = is_mesh,
    )

class YBakeProject(bpy.types.PropertyGroup):
    targets: CollectionProperty(type=YBakeProjectObject)
    references: CollectionProperty(type=YBakeProjectObject)
    active_target_index: IntProperty(default=0)
    active_reference_index: IntProperty(default=0)

class YBakeProjectPopover(bpy.types.UIList):
    bl_idname = 'Y_UL_bake_project_objects'
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname, index):
        row = layout.row(align=True)
        row.prop(item, "object", text="", emboss=False, icon='OBJECT_DATA')

class YBakeProjectTab(bpy.types.Panel):
    bl_idname = "wm.y_multibake_project"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_label = 'Bake Project'
    bl_ui_units_x = 16
    def draw(self, context):
        layout = self.layout
        node_tree = get_active_ypaint_node().node_tree
        project = node_tree.yp_bake_project
        self.draw_bakeproj_ui(layout, project)

    def draw_bakeproj_ui(self, layout: UILayout | None, project):
        layout.template_list(
            "Y_UL_bake_project_objects", "",
            project, "targets",
            project, "active_target_index",
            rows=3
        )

        layout.label(text="References")
        layout.template_list(
            "Y_UL_bake_project_objects", "",
            project, "references",
            project, "active_reference_index",
            rows=3
        )

    @classmethod
    def poll(cls, context):
        return get_active_ypaint_node()


classes = (
    YBakeProjectObject,
    YBakeProject,
    YBakeProjectPopover,
    YBakeProjectTab,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.ShaderNodeTree.yp_bake_project = bpy.props.PointerProperty(type=YBakeProject)




def unregister():
    del bpy.types.ShaderNodeTree.yp_bake_project
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)