bl_info = {
    "name": "Proportional Scaler and Color Changer with Shader2",
    "blender": (2, 80, 0),
    "category": "3D View",
}

import bpy

# Clase para propiedades del escalador proporcional
class ProportionalScalerProperties(bpy.types.PropertyGroup):
    target_object: bpy.props.PointerProperty(
        name="Target Object",
        type=bpy.types.Object,
        description="Object to apply transformations"
    )

    # Propiedad de radio
    radius: bpy.props.FloatProperty(
        name="Radius",
        default=1.0,
        min=0.0,
        max=1.0,
        description="Radius value for the Math node",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad de umbral
    threshold: bpy.props.FloatProperty(
        name="Threshold",
        default=0.0,
        min=-1.0,
        max=1.0,
        description="Threshold value for the Greater Than node",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para usar textura de ruido personalizada
    use_custom_noise: bpy.props.BoolProperty(
        name="Custom Noise Texture",
        default=False,
        description="Use custom noise texture settings",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para la escala del ruido
    noise_scale: bpy.props.FloatProperty(
        name="Noise Scale",
        default=2.0,
        min=0.0,
        max=10000.0,
        description="Scale of the noise texture",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para el detalle del ruido
    noise_detail: bpy.props.IntProperty(
        name="Noise Detail",
        default=3,
        min=0,
        max=16,
        description="Detail of the noise texture",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para la rugosidad del ruido
    noise_roughness: bpy.props.FloatProperty(
        name="Noise Roughness",
        default=0.5,
        min=0.0,
        max=1.0,
        description="Roughness of the noise texture",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para la distorsion del ruido
    noise_distortion: bpy.props.FloatProperty(
        name="Noise Distortion",
        default=0.4,
        min=0.0,
        max=10.0,
        description="Distortion of the noise texture",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para usar un degradado de color personalizado
    use_custom_color_ramp: bpy.props.BoolProperty(
        name="Custom Color Ramp",
        default=False,
        description="Use custom color ramp settings",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para la dureza del shader
    hardness: bpy.props.FloatProperty(
        name="Hardness",
        default=1.0,
        min=0.0,
        max=50000.0,
        description="Hardness value for the shader node Multiply4",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para el primer color del degradado
    color1: bpy.props.FloatVectorProperty(
        name="Color 1",
        subtype='COLOR',
        default=(1.0, 0.0, 0.0, 1.0),
        size=4,  # Ensure the property is defined as an RGBA vector
        min=0.0,
        max=1.0,
        description="Color 1 for the Color Ramp 3",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para el segundo color del degradado
    color2: bpy.props.FloatVectorProperty(
        name="Color 2",
        subtype='COLOR',
        default=(0.0, 0.0, 1.0, 1.0),
        size=4,  # Ensure the property is defined as an RGBA vector
        min=0.0,
        max=1.0,
        description="Color 2 for the Color Ramp 3",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para la posicion del primer marcador del degradado
    color_ramp3_pos1: bpy.props.FloatProperty(
        name="Color Ramp 3 Position 1",
        default=0.0,
        min=0.0,
        max=1.0,
        description="Position for the first marker of Color Ramp 3",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para la posicion del segundo marcador del degradado
    color_ramp3_pos2: bpy.props.FloatProperty(
        name="Color Ramp 3 Position 2",
        default=1.0,
        min=0.0,
        max=1.0,
        description="Position for the second marker of Color Ramp 3",
        update=lambda self, context: self.update_shader(context)
    )

    # Propiedad para habilitar la opcion de rotacion
    rotation_option: bpy.props.BoolProperty(
        name="Rotation Option",
        default=False,
        description="Enable rotation option",
    )

    # Propiedad para el valor de entrada de rotacion
    rotation_input: bpy.props.FloatProperty(
        name="Rotation Input",
        default=0.0,
        description="Input value for rotation",
        update=lambda self, context: self.update_rotation(context)
    )

    # Metodo para actualizar el shader
    def update_shader(self, context):
        if self.target_object and self.target_object.active_material:
            mat = self.target_object.active_material
            if mat.node_tree:
                nodes = mat.node_tree.nodes
                math_node = nodes.get("Math")
                greater_than_node = nodes.get("Greater Than")
                noise_node = nodes.get("Noise Texture")
                color_ramp_node = nodes.get("ColorRamp")
                color_ramp2_node = nodes.get("Color Ramp 2")
                color_ramp3_node = nodes.get("Color Ramp 3")
                multiply4_node = nodes.get("Multiply4")
                if math_node:
                    math_node.inputs[1].default_value = self.radius
                if greater_than_node:
                    greater_than_node.inputs[1].default_value = self.threshold
                if self.use_custom_noise and noise_node:
                    noise_node.inputs['Scale'].default_value = self.noise_scale
                    noise_node.inputs['Detail'].default_value = self.noise_detail
                    noise_node.inputs['Roughness'].default_value = self.noise_roughness
                    noise_node.inputs['Distortion'].default_value = self.noise_distortion
                if self.use_custom_color_ramp and color_ramp_node:
                    color_ramp_node.color_ramp.elements[1].position = 0.5
                if color_ramp3_node:
                    color_ramp3_node.color_ramp.elements[0].position = self.color_ramp3_pos1
                    color_ramp3_node.color_ramp.elements[1].position = self.color_ramp3_pos2
                    color_ramp3_node.color_ramp.elements[0].color = self.color1
                    color_ramp3_node.color_ramp.elements[1].color = self.color2
                if multiply4_node:
                    multiply4_node.inputs[1].default_value = self.hardness

    # Metodo para actualizar la rotacion
    def update_rotation(self, context):
        if self.target_object and self.target_object.active_material:
            mat = self.target_object.active_material
            if mat.node_tree:
                nodes = mat.node_tree.nodes
                mult6_node = nodes.get("Multiply6")
                if mult6_node:
                    mult6_node.inputs[1].default_value = self.rotation_input

# Operador para crear un cubo
class OBJECT_OT_create_cube(bpy.types.Operator):
    bl_idname = "object.create_cube"
    bl_label = "Create Cube"    
    bl_description = "Create a new cube with a customized shader and set it as the target object"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        bpy.ops.mesh.primitive_cube_add()  # Agrega un cubo
        cube = context.active_object  # Obtiene el objeto activo
        context.scene.proportional_scaler.target_object = cube  # Establece el cubo como objeto objetivo
        
        scaler_props = context.scene.proportional_scaler
        
        # Agrega un material con configuracion de shader personalizado
        mat = bpy.data.materials.new(name="CubeMaterial")
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links

        if 'Principled BSDF' in nodes:
            nodes.remove(nodes['Principled BSDF'])

        tex_coord = nodes.new(type="ShaderNodeTexCoord")
        vec_length = nodes.new(type="ShaderNodeVectorMath")
        vec_length.operation = 'LENGTH'
        noise_node = nodes.new(type="ShaderNodeTexNoise")
        noise_node.name = "Noise Texture"
        mix_node = nodes.new(type="ShaderNodeMixRGB")
        mix_node.blend_type = 'LINEAR_LIGHT'
        mix_node.inputs['Fac'].default_value = 0.25

        color_ramp_node = nodes.new(type="ShaderNodeValToRGB")
        color_ramp_node.color_ramp.elements[1].position = 0.5
        color_ramp_node.color_ramp.elements[0].position = 0.240
        color_ramp_node.color_ramp.interpolation = 'EASE'

        math_node = nodes.new(type="ShaderNodeMath")
        math_node.operation = 'COMPARE'
        math_node.name = "Math"
        math_node.inputs[1].default_value = scaler_props.radius
        math_node.inputs[2].default_value = 0.01  # Epsilon value

        separate_xyz1 = nodes.new(type="ShaderNodeSeparateXYZ")
        separate_xyz2 = nodes.new(type="ShaderNodeSeparateXYZ")

        map_range = nodes.new(type="ShaderNodeMapRange")
        map_range.inputs['From Min'].default_value = -1.0
        map_range.inputs['From Max'].default_value = 1.0
        map_range.inputs['To Min'].default_value = 1.0
        map_range.inputs['To Max'].default_value = 0.0

        greater_than = nodes.new(type="ShaderNodeMath")
        greater_than.operation = 'GREATER_THAN'
        greater_than.name = "Greater Than"
        greater_than.inputs[1].default_value = scaler_props.threshold

        multiply1 = nodes.new(type="ShaderNodeMath")
        multiply1.operation = 'MULTIPLY'
        multiply1.name = "Math2"

        multiply2 = nodes.new(type="ShaderNodeMath")
        multiply2.operation = 'MULTIPLY'
        multiply2.name = "Multiply2"

        multiply3 = nodes.new(type="ShaderNodeMath")
        multiply3.operation = 'ADD'
        multiply3.name = "Multiply3"

        multiply4 = nodes.new(type="ShaderNodeMath")
        multiply4.operation = 'MULTIPLY'
        multiply4.name = "Multiply4"
        multiply4.inputs[1].default_value = scaler_props.hardness

        principled_volume = nodes.new(type="ShaderNodeVolumePrincipled")
        output_node = nodes.get('Material Output')

        separate_xyz = nodes.new(type="ShaderNodeSeparateXYZ")
        color_ramp2_node = nodes.new(type="ShaderNodeValToRGB")
        color_ramp2_node.name = "Color Ramp 2"
        color_ramp2_node.color_ramp.interpolation = 'EASE'

        color_ramp3_node = nodes.new(type="ShaderNodeValToRGB")
        color_ramp3_node.name = "Color Ramp 3"

        # Nuevos nodos para la opcion de rotacion
        mapping_node = nodes.new(type="ShaderNodeMapping")
        vec_mult_node = nodes.new(type="ShaderNodeVectorMath")
        vec_mult_node.operation = 'MULTIPLY'
        combine_xyz_node = nodes.new(type="ShaderNodeCombineXYZ")
        vec_length_node = nodes.new(type="ShaderNodeVectorMath")
        vec_length_node.operation = 'LENGTH'
        mult6_node = nodes.new(type="ShaderNodeMath")
        mult6_node.operation = 'MULTIPLY'
        mult6_node.name = "Multiply6"

        # Configura las conexiones para la rotacion
        links.new(tex_coord.outputs['Object'], mapping_node.inputs['Vector'])
        links.new(tex_coord.outputs['Object'], vec_mult_node.inputs[0])
        vec_mult_node.inputs[1].default_value = (1.0, 1.0, 0.0)

        links.new(vec_mult_node.outputs['Vector'], vec_length_node.inputs['Vector'])
        links.new(vec_length_node.outputs['Value'], mult6_node.inputs[0])
        mult6_node.inputs[1].default_value = scaler_props.rotation_input
        links.new(mult6_node.outputs['Value'], combine_xyz_node.inputs['Z'])

        # Configura las conexiones para el resto de los nodos (sin cambios desde el codigo anterior)
        links.new(noise_node.outputs['Color'], mix_node.inputs['Color2'])
        links.new(mix_node.outputs['Color'], vec_length.inputs['Vector'])
        links.new(mix_node.outputs['Color'], separate_xyz2.inputs['Vector'])
        links.new(vec_length.outputs['Value'], math_node.inputs[0])
        links.new(math_node.outputs['Value'], multiply1.inputs[0])
        links.new(greater_than.outputs['Value'], multiply1.inputs[1])
        links.new(separate_xyz1.outputs['Z'], greater_than.inputs[0])
        links.new(mapping_node.outputs['Vector'], separate_xyz1.inputs[0])
        links.new(combine_xyz_node.outputs['Vector'], mapping_node.inputs['Rotation'])
        links.new(mapping_node.outputs['Vector'], noise_node.inputs['Vector'])
        links.new(mapping_node.outputs['Vector'], mix_node.inputs['Color1'])
        links.new(separate_xyz2.outputs['Z'], map_range.inputs['Value'])
        links.new(map_range.outputs['Result'], color_ramp_node.inputs['Fac'])
        links.new(color_ramp_node.outputs['Color'], multiply2.inputs[0])
        links.new(multiply1.outputs['Value'], multiply3.inputs[0])
        links.new(multiply1.outputs['Value'], multiply2.inputs[1])
        links.new(multiply2.outputs['Value'], multiply4.inputs[0])
        links.new(multiply4.outputs['Value'], multiply3.inputs[1])
        links.new(multiply3.outputs['Value'], principled_volume.inputs['Emission Strength'])
        links.new(principled_volume.outputs['Volume'], output_node.inputs['Volume'])
        links.new(mapping_node.outputs['Vector'], separate_xyz.inputs['Vector'])
        links.new(separate_xyz.outputs['Z'], color_ramp2_node.inputs['Fac'])
        links.new(color_ramp2_node.outputs['Color'], mix_node.inputs['Fac'])

        links.new(noise_node.outputs['Fac'], color_ramp3_node.inputs['Fac'])
        links.new(color_ramp3_node.outputs['Color'], principled_volume.inputs['Emission Color'])

        # Assign material to cube
        cube.data.materials.append(mat)

        # Agrega nodos de animacion por defecto
        default_animation_nodes = {
            "Math": {"default_value": 0.25, "location": (50, 150)},
            "Math2": {"default_value": 0.95, "location": (50, 50)},
            "Math": {"default_value": 0.8854, "location": (100, 200)},
            "Multiply6": {"default_value": 0, "location": (30, 250)},
            "Multiply6": {"default_value": 1.8, "location": (150, 200)}
        }

        for node_name, node_props in default_animation_nodes.items():
            bpy.data.materials[mat.name].node_tree.nodes[node_name].inputs[1].default_value = node_props['default_value']
            bpy.data.materials[mat.name].node_tree.nodes[node_name].location = node_props['location']

        return {'FINISHED'}

# Operador para crear una animacion de onda expansiva
class OBJECT_OT_create_shockwave_animation(bpy.types.Operator):
    bl_idname = "object.create_shockwave_animation"
    bl_label = "Create Shockwave Animation"
    bl_description = "Create a default animation setup for the shockwave"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # Llama al operador para crear un cubo
        bpy.ops.object.create_cube()
        cube = context.active_object
        mat = cube.active_material

        if mat:
            nodes = mat.node_tree.nodes

            if nodes:
                math_node = nodes.get("Math")
                math2_node = nodes.get("Math2")
                multiply6_node = nodes.get("Multiply6")

                if math_node and math2_node and multiply6_node:
                    # Animation keyframes setup
                    math_node.inputs[1].default_value = 0.0
                    multiply6_node.inputs[1].default_value = 0.0

                    # Establecer fotograma clave para el valor inicial
                    math_node.inputs[1].keyframe_insert(data_path="default_value", frame=1)
                    multiply6_node.inputs[1].keyframe_insert(data_path="default_value", frame=1)

                    # Establecer el valor final en 100 (por ejemplo, en el fotograma 100)
                    math_node.inputs[1].default_value = 1.0
                    multiply6_node.inputs[1].default_value = 8.88

                    # Establecer fotograma clave para el valor final
                    math_node.inputs[1].keyframe_insert(data_path="default_value", frame=100)
                    multiply6_node.inputs[1].keyframe_insert(data_path="default_value", frame=100)

        return {'FINISHED'}

# Panel en el espacio 3D para mostrar las opciones de escalado y cambio de color proporcional
class VIEW3D_PT_proportional_scaler(bpy.types.Panel):
    bl_label = "Proportional Scaler and Color Changer"
    bl_idname = "VIEW3D_PT_proportional_scaler"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Tool'

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        scaler_props = scene.proportional_scaler

        # Boton de operador para crear un cubo
        layout.operator("object.create_cube", text="Create Cube")
        layout.prop(scaler_props, "target_object")
        if scaler_props.target_object:
            layout.prop(scaler_props, "radius", text="Radius")
            layout.prop(scaler_props, "threshold", text="Sphere")
            layout.prop(scaler_props, "use_custom_noise", text="Custom Noise Texture")
            if scaler_props.use_custom_noise:
                layout.prop(scaler_props, "noise_scale", text="Noise Scale")
                layout.prop(scaler_props, "noise_detail", text="Noise Detail")
                layout.prop(scaler_props, "noise_roughness", text="Noise Roughness")
                layout.prop(scaler_props, "noise_distortion", text="Noise Distortion")
            layout.prop(scaler_props, "use_custom_color_ramp", text="Custom Color Ramp")
            if scaler_props.use_custom_color_ramp:
                layout.prop(scaler_props, "hardness", text="Hardness")
            layout.prop(scaler_props, "color1", text="Color 1")
            layout.prop(scaler_props, "color2", text="Color 2")
            layout.prop(scaler_props, "color_ramp3_pos1", text="Color Ramp 3 Position 1")
            layout.prop(scaler_props, "color_ramp3_pos2", text="Color Ramp 3 Position 2")
            
           # Opcion de rotacion
            layout.label(text="Rotation:")
            layout.prop(scaler_props, "rotation_input", text="Rotation Input")

        # Botones de operadores para aplicar configuraciones y crear animacion de onda expansiva
        layout.operator("object.apply_scale_and_color", text="Apply Settings")
        layout.operator("object.create_shockwave_animation", text="Create Shockwave Animation")


# Operador para mostrar el panel de escalado proporcional
class VIEW3D_OT_show_proportional_scaler(bpy.types.Operator):
    bl_idname = "view3d.show_proportional_scaler"
    bl_label = "Show Proportional Scaler"
    bl_description = "Show the proportional scaler panel"

    def execute(self, context):
        # Llama al panel de escalado proporcional
        bpy.ops.wm.call_panel(name="VIEW3D_PT_proportional_scaler")
        return {'FINISHED'}

addon_keymaps = []

# Lista de clases a registrar
classes = (
     ProportionalScalerProperties,  # Propiedades para el escalado proporcional
    OBJECT_OT_create_cube,  # Operador para crear un cubo con una configuracion de shader personalizada
    OBJECT_OT_create_shockwave_animation,  # Operador para crear una animacion de onda expansiva
    VIEW3D_PT_proportional_scaler,  # Panel para mostrar las opciones de escalado proporcional y cambio de color
    VIEW3D_OT_show_proportional_scaler, # Operador para mostrar el panel de escalado proporcional
)

# Funcion de registro de las clases y los keymaps
def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.proportional_scaler = bpy.props.PointerProperty(type=ProportionalScalerProperties)

    # Register keymap
    wm = bpy.context.window_manager
    km = wm.keyconfigs.addon.keymaps.new(name='3D View', space_type='VIEW_3D')
    kmi = km.keymap_items.new(VIEW3D_OT_show_proportional_scaler.bl_idname, 'K', 'PRESS', shift=True)
    addon_keymaps.append((km, kmi))

# Funcion de desregistro de las clases y los keymaps
def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.proportional_scaler

    # Unregister keymap
    for    km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)
    addon_keymaps.clear()

if __name__ == "__main__":
    register()


