from manim import *
import numpy as np 

class ProjectionScene(Scene):
    def construct(self): 

        title = Tex(r"2D Projection and Derivation", color = YELLOW).to_edge(UP)
        self.play(Write(title))

        divider = DashedLine(start=4*DOWN, end=3*UP, dash_length=0.1)
        self.add(divider)

        axes = Axes(
            x_range=[0,10,1], y_range=[0,10,1], 
            x_length = 6, y_length = 6, 
            tips=True,
            axis_config={"include_numbers": True}
        ).to_corner(DOWN + LEFT, buff=0.5)
        self.play(Create(axes))

        u_vec = np.array([3,5])
        v_vec = np.array([6,3])

        def vector_arrow(vec, color): 
            return Arrow(
                start = axes.c2p(0,0), 
                end = axes.c2p(vec[0], vec[1]), 
                buff = 0,
                color = color, 
                max_stroke_width_to_length_ratio=3
            )
        
        u_arrow = vector_arrow(u_vec, BLUE)
        v_arrow = vector_arrow(v_vec, GREEN)

        u_label = MathTex(r"\vec{u}", color = BLUE).next_to(u_arrow.get_end(), UP)
        v_label = MathTex(r"\vec{v}", color = GREEN).next_to(v_arrow.get_end(), RIGHT)

        self.play(GrowArrow(u_arrow), FadeIn(u_label))
        self.play(GrowArrow(v_arrow), FadeIn(v_label))

        def project(u, v): 
            return np.dot(u, v) / np.dot(v,v)
        
        lamb = project(u_vec, v_vec)
        projection = lamb * v_vec

        proj_arrow = vector_arrow(projection, YELLOW)
        proj_label = MathTex(r"\lambda\vec{v}", color=YELLOW, font_size = 30).next_to(proj_arrow.get_end(), DOWN)

        self.play(GrowArrow(proj_arrow), FadeIn(proj_label))

        perp_line = Arrow(
            start = axes.c2p(projection[0], projection[1]), 
            end = axes.c2p(u_vec[0], u_vec[1]),
            buff = 0,
            color = RED
        )
        perp_label = MathTex(r"\vec{p}=\vec{u}-\lambda\vec{v}", color = RED, font_size = 30).next_to(perp_line.get_center(), RIGHT)
        self.play(Create(perp_line), FadeIn(perp_label))

        right_center = divider.get_center() + 3.5*RIGHT
        line1 = MathTex(
            r"\lambda \vec{v} \text{ is the projection of } \vec{u} \text{ onto } \vec{v}",
            font_size=30,
        )

        line2 = MathTex(
            r"\vec{p} = \vec{u} - \lambda \vec{v}, \quad \text{with } \vec{p} \perp \vec{v}",
            font_size=30,
        )

        line3 = MathTex(
            r"\vec{p} \cdot \vec{v}"
            r" = (\vec{u} - \lambda \vec{v}) \cdot \vec{v}"
            r" = \vec{u} \cdot \vec{v} - \lambda \, \vec{v} \cdot \vec{v}"
            r" = 0",
            font_size=30,
        )

        line4 = MathTex(
            r"\Rightarrow \quad \lambda"
            r" = \dfrac{\vec{u} \cdot \vec{v}}{\vec{v} \cdot \vec{v}}",
            font_size=30,
        )
        u_dot_v = np.dot(u_vec, v_vec)
        v_dot_v = np.dot(v_vec, v_vec)
        lam_val = project(u_vec, v_vec)

        line5 = MathTex(
            rf"\text{{Example: }}"
            rf"\vec{{u}} = \begin{{pmatrix}} {u_vec[0]} \\ {u_vec[1]} \end{{pmatrix}},"
            rf"\quad"
            rf"\vec{{v}} = \begin{{pmatrix}} {v_vec[0]} \\ {v_vec[1]} \end{{pmatrix}}",
            font_size=30,
        )

        line6 = MathTex(
            rf"\lambda = "
            rf"\frac{{\begin{{pmatrix}} {u_vec[0]} \\ {u_vec[1]} \end{{pmatrix}}"
            rf" \cdot \begin{{pmatrix}} {v_vec[0]} \\ {v_vec[1]} \end{{pmatrix}}}}"
            rf"{{\begin{{pmatrix}} {v_vec[0]} \\ {v_vec[1]} \end{{pmatrix}}"
            rf" \cdot \begin{{pmatrix}} {v_vec[0]} \\ {v_vec[1]} \end{{pmatrix}}}}"
            rf" = \frac{{{int(u_dot_v)}}}{{{int(v_dot_v)}}}"
            rf" = {lam_val:.3f}",
            font_size=30,
        )
        derivation = VGroup(line1, line2, line3, line4, line5, line6)
        derivation.arrange(DOWN, aligned_edge=LEFT, buff = 0.4).move_to(right_center)

        
        for line in derivation:
            self.play(Write(line, run_time=2))
            self.wait(2)



