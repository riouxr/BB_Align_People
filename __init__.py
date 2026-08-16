# BB Align People - orient selected objects toward the active object.
# Copyright (C) 2026 Blender Bob
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along
# with this program. If not, see <https://www.gnu.org/licenses/>.

bl_info = {
    "name": "BB Align People",
    "author": "Blender Bob",
    "version": (1, 0, 1),
    "blender": (4, 5, 0),
    "location": "View3D > N Panel > Animation",
    "description": "Orient selected objects so their local -Y axis points toward the active object",
    "category": "Animation",
}

import bpy
from mathutils import Vector


class BBALIGNPEOPLE_OT_orient(bpy.types.Operator):
    bl_idname = "bb_align_people.orient"
    bl_label = "Orient"
    bl_description = "Orient selected objects so their local -Y axis points toward the active object"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        active = context.active_object

        if active is None:
            self.report({'WARNING'}, "No active object selected")
            return {'CANCELLED'}

        selected = [obj for obj in context.selected_objects if obj != active]

        if not selected:
            self.report({'WARNING'}, "Select objects and make one the active object")
            return {'CANCELLED'}

        target_location = active.matrix_world.translation.copy()

        for obj in selected:
            obj_location = obj.matrix_world.translation.copy()
            direction = target_location - obj_location

            if direction.length < 0.000001:
                continue

            direction.normalize()

            # Make local -Y point toward the active object.
            # Keep local Z as the up direction.
            rotation = direction.to_track_quat('-Y', 'Z')

            obj.rotation_mode = 'QUATERNION'
            obj.rotation_quaternion = rotation

        self.report(
            {'INFO'},
            f"Oriented {len(selected)} object(s) toward {active.name}"
        )

        return {'FINISHED'}


class BBALIGNPEOPLE_PT_panel(bpy.types.Panel):
    bl_label = "BB Align People"
    bl_idname = "BBALIGNPEOPLE_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Animation"

    def draw(self, context):
        layout = self.layout

        row = layout.row()
        row.scale_y = 1.5
        row.operator(
            "bb_align_people.orient",
            text="Orient",
            icon='ORIENTATION_GIMBAL'
        )


classes = (
    BBALIGNPEOPLE_OT_orient,
    BBALIGNPEOPLE_PT_panel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
