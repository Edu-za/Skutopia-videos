"""
Vector Fields Example
=====================
Learn how to visualize vector fields - Perfect for Skutopia Academy!

Render: python -m skutopia -pqh animations/examples/04_vector_fields.py VectorFieldDemo
"""

from skutopia import Scene, VectorField, NumberPlane, Text
from skutopia.animation.creation import Create, Write
from skutopia.animation.fading import FadeOut
from skutopia import UP
import numpy as np


class VectorFieldDemo(Scene):
    """Demonstrates vector field visualization."""
    
    def construct(self):
        # Title
        title = Text("Vector Field Visualization", font_size=36)
        title.to_edge(UP)
        
        # Create coordinate plane
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1],
            background_line_style={"stroke_opacity": 0.4}
        )
        
        # Define vector field function (rotational field)
        def rotational_field(pos):
            x, y = pos[0], pos[1]
            return np.array([y, -x, 0])
        
        # Create vector field
        field = VectorField(
            rotational_field,
            colors=["#3b82f6", "#ef4444"]
        )
        
        # Animate
        self.play(Write(title))
        self.wait(0.5)
        
        self.play(Create(plane))
        self.wait(0.5)
        
        self.play(Create(field))
        self.wait(3)
        
        # Clean up
        self.play(FadeOut(title), FadeOut(plane), FadeOut(field))


class GradientField(Scene):
    """Demonstrates a gradient vector field."""
    
    def construct(self):
        # Title
        title = Text("Gradient Field", font_size=36)
        title.to_edge(UP)
        
        # Plane
        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
        )
        
        # Gradient field (points away from origin)
        def gradient_field(pos):
            x, y = pos[0], pos[1]
            magnitude = np.sqrt(x**2 + y**2)
            if magnitude == 0:
                return np.array([0, 0, 0])
            return np.array([x/magnitude, y/magnitude, 0])
        
        field = VectorField(gradient_field, colors=["#10b981", "#3b82f6"])
        
        # Animate
        self.play(Write(title))
        self.play(Create(plane))
        self.play(Create(field))
        self.wait(3)


class ElectricField(Scene):
    """Demonstrates an electric field (inverse square law)."""
    
    def construct(self):
        # Title
        title = Text("Electric Field (Point Charge)", font_size=36)
        title.to_edge(UP)
        
        # Plane
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1],
        )
        
        # Electric field
        def electric_field(pos):
            x, y = pos[0], pos[1]
            r_squared = x**2 + y**2
            if r_squared < 0.1:  # Avoid singularity
                return np.array([0, 0, 0])
            magnitude = 1 / r_squared
            r = np.sqrt(r_squared)
            return magnitude * np.array([x/r, y/r, 0])
        
        field = VectorField(
            electric_field,
            colors=["#f59e0b", "#ef4444"],
            max_magnitude=2
        )
        
        # Animate
        self.play(Write(title))
        self.play(Create(plane))
        self.play(Create(field))
        self.wait(3)
