bl_info = {'name': 'Roblox Batch Exporter', 'blender': (4, 0, 0), 'category': 'Import-Export', 'version': (0, 1, 0)}
import bpy
import json
import re
from pathlib import Path
from bpy_extras.io_utils import ExportHelper

class ExportAssets(bpy.types.Operator, ExportHelper):
    bl_idname = 'export_scene.roblox_batch'
    bl_label = 'Roblox Batch FBX'
    filename_ext = '.fbx'

    def execute(self, context):
        folder = Path(self.filepath).parent
        selected = list(context.selected_objects)
        active = context.view_layer.objects.active
        meshes = [o for o in selected if o.type == 'MESH']
        if not meshes:
            self.report({'ERROR'}, 'Select at least one mesh')
            return {'CANCELLED'}
        report = []
        try:
            for obj in meshes:
                name = re.sub(r'[^a-zA-Z0-9_-]', '_', obj.name) or 'mesh'
                path = folder / (name + '.fbx')
                i = 1
                while path.exists():
                    path = folder / f'{name}_{i}.fbx'
                    i += 1
                if not obj.data.polygons:
                    report.append({'name': obj.name, 'status': 'skipped: empty mesh'})
                    continue
                bpy.ops.object.select_all(action='DESELECT')
                obj.select_set(True)
                context.view_layer.objects.active = obj
                result = bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True)
                report.append({'name': obj.name, 'file': path.name, 'faces': len(obj.data.polygons), 'status': 'exported' if 'FINISHED' in result else 'failed'})
            manifest = folder / 'asset_manifest.json'
            i = 1
            while manifest.exists():
                manifest = folder / f'asset_manifest_{i}.json'
                i += 1
            manifest.write_text(json.dumps(report, indent=2), encoding='utf-8')
        finally:
            bpy.ops.object.select_all(action='DESELECT')
            for obj in selected:
                obj.select_set(True)
            context.view_layer.objects.active = active
        return {'FINISHED'}

def menu(self, context):
    self.layout.operator(ExportAssets.bl_idname)

def register():
    bpy.utils.register_class(ExportAssets)
    bpy.types.TOPBAR_MT_file_export.append(menu)

def unregister():
    bpy.types.TOPBAR_MT_file_export.remove(menu)
    bpy.utils.unregister_class(ExportAssets)

if __name__ == '__main__':
    register()
