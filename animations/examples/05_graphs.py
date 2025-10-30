"""
Graphs and Functions Example
=============================
Learn how to plot mathematical functions.

Render: python -m skutopia -pql animations/examples/05_graphs.py GraphDemo
"""

from skutopia import Scene, Axes, Text
from skutopia.animation.creation import Create, Write
from skutopia import UP
import numpy as np


class GraphDemo(Scene):
    """Demonstrates function graphing."""
    
    def construct(self):
        # Title
        title = Text("Function Graphs", font_size=36)
        title.to_edge(UP)
        
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": "#3b82f6"}
        )
        
        # Create function graphs
        parabola = axes.plot(lambda x: x**2, color="#ef4444")
        sine = axes.plot(lambda x: np.sin(2*x), color="#10b981")
        
        # Labels
        parabola_label = axes.get_graph_label(parabola, label="x^2")
        sine_label = axes.get_graph_label(sine, label=r"\sin(2x)")
        
        # Animate
        self.play(Write(title))
        self.wait(0.5)
        
        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Create(parabola), Write(parabola_label))
        self.wait(1)
        
        self.play(Create(sine), Write(sine_label))
        self.wait(2)
