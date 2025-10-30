Reference Manual
================

This reference manual details modules, functions, and variables included in
Skutopia, describing what they are and what they do.  For learning how to use
Skutopia, see :doc:`tutorials/index`.  For a list of changes since the last release, see
the :doc:`changelog`.

.. warning:: The pages linked to here are currently a work in progress.

Inheritance Graphs
------------------

Animations
**********

.. inheritance-diagram::
   skutopia.animation.animation
   skutopia.animation.changing
   skutopia.animation.composition
   skutopia.animation.creation
   skutopia.animation.fading
   skutopia.animation.growing
   skutopia.animation.indication
   skutopia.animation.movement
   skutopia.animation.numbers
   skutopia.animation.rotation
   skutopia.animation.specialized
   skutopia.animation.speedmodifier
   skutopia.animation.transform
   skutopia.animation.transform_matching_parts
   skutopia.animation.updaters.mobject_update_utils
   skutopia.animation.updaters.update
   :parts: 1
   :top-classes: skutopia.animation.animation.Animation

Cameras
*******

.. inheritance-diagram::
   skutopia.camera.camera
   skutopia.camera.mapping_camera
   skutopia.camera.moving_camera
   skutopia.camera.multi_camera
   skutopia.camera.three_d_camera
   :parts: 1
   :top-classes: skutopia.camera.camera.Camera, skutopia.mobject.mobject.Mobject

Mobjects
********

.. inheritance-diagram::
   skutopia.mobject.frame
   skutopia.mobject.geometry.arc
   skutopia.mobject.geometry.boolean_ops
   skutopia.mobject.geometry.line
   skutopia.mobject.geometry.polygram
   skutopia.mobject.geometry.shape_matchers
   skutopia.mobject.geometry.tips
   skutopia.mobject.graph
   skutopia.mobject.graphing.coordinate_systems
   skutopia.mobject.graphing.functions
   skutopia.mobject.graphing.number_line
   skutopia.mobject.graphing.probability
   skutopia.mobject.graphing.scale
   skutopia.mobject.logo
   skutopia.mobject.matrix
   skutopia.mobject.mobject
   skutopia.mobject.table
   skutopia.mobject.three_d.polyhedra
   skutopia.mobject.three_d.three_d_utils
   skutopia.mobject.three_d.three_dimensions
   skutopia.mobject.svg.brace
   skutopia.mobject.svg.svg_mobject
   skutopia.mobject.text.code_mobject
   skutopia.mobject.text.numbers
   skutopia.mobject.text.tex_mobject
   skutopia.mobject.text.text_mobject
   skutopia.mobject.types.image_mobject
   skutopia.mobject.types.point_cloud_mobject
   skutopia.mobject.types.vectorized_mobject
   skutopia.mobject.value_tracker
   skutopia.mobject.vector_field
   :parts: 1
   :top-classes: skutopia.mobject.mobject.Mobject

Scenes
******

.. inheritance-diagram::
   skutopia.scene.moving_camera_scene
   skutopia.scene.scene
   skutopia.scene.scene_file_writer
   skutopia.scene.three_d_scene
   skutopia.scene.vector_space_scene
   skutopia.scene.zoomed_scene
   :parts: 1
   :top-classes: skutopia.scene.scene.Scene, skutopia.scene.scene.RerunSceneHandler


Module Index
------------

.. toctree::
   :maxdepth: 3

   reference_index/animations
   reference_index/cameras
   reference_index/configuration
   reference_index/mobjects
   reference_index/scenes
   reference_index/utilities_misc
