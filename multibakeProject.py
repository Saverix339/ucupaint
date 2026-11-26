import bpy, re, time, math, bmesh
from bpy.props import *
from mathutils import *
from .common import *
from .bake_common import *
from .subtree import *
from .input_outputs import *
from .node_connections import *
from .node_arrangements import *
from . import lib, layer_common, mask_common, ImageAtlas, UDIM, vector_displacement_lib, vector_displacement, BaseOperator

def is_mesh(obj):
    return obj.type == 'MESH'

class YBakeProjectObject():
    object: PointerProperty{
        type = bpy.types.Object,
        poll = poll_mesh,
    }
class MultibakeProject(bpy.types.Operator, BaseOperator):

class YBakeProjectTab(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_label = 'Bake Project'
    #This is on the same ucupaint tab.
    def draw(self, context):
        layout = self.layout
        project = context.scene.yp_bake_project


classes = (
    MultibakeProject,
    YBakeProjectTab,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    # Links the node to the shader tree, not the .blend scene
    bpy.types.ShaderNodeTree.yp_bake_project = bpy.types.PointerProperty(type=YBakeProject)



def unregister():
    del bpy.types.ShaderNodeTree.yp_bake_project
    for cls in classes:
        bpy.utils.unregister_class(cls)