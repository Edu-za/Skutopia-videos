from manim import *

# Skutopia Academy Brand Colors
SKUTOPIA_GREEN = "#1A5F4F"  # Dark teal green from image
SKUTOPIA_YELLOW = "#F5B841"  # Yellow/gold from "Engage"
SKUTOPIA_WHITE = "#FFFFFF"
SKUTOPIA_BG = "#FAFAFA"  # Off-white for better contrast

config.background_color = SKUTOPIA_BG


class SkutopiaIntro(Scene):
    """Introduction scene with Skutopia Academy branding"""
    
    def construct(self):
        # Skutopia Academy Logo/Title
        title = Text("Skutopia Academy", font_size=60, weight=BOLD, color=SKUTOPIA_GREEN)
        subtitle = Text("The Success Academy", font_size=32, color=SKUTOPIA_YELLOW)
        subtitle.next_to(title, DOWN, buff=0.3)
        
        # Tagline
        tagline = VGroup(
            Text("learn", font_size=48, weight=BOLD, color=SKUTOPIA_YELLOW),
            Text("lead", font_size=48, weight=BOLD, color=SKUTOPIA_WHITE),
            Text("succeed", font_size=48, weight=BOLD, color=SKUTOPIA_WHITE)
        ).arrange(DOWN, buff=0.2)
        
        # Add green background box for tagline
        bg_rect = Rectangle(
            width=tagline.width + 1,
            height=tagline.height + 0.8,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=1,
            stroke_width=0
        )
        bg_rect.move_to(tagline)
        tagline_group = VGroup(bg_rect, tagline)
        
        # Animate intro
        self.play(FadeIn(title, scale=1.2), run_time=1)
        self.play(Write(subtitle), run_time=0.8)
        self.wait(0.5)
        
        # Move to corner
        logo_group = VGroup(title, subtitle)
        self.play(
            logo_group.animate.scale(0.4).to_corner(UL, buff=0.5),
            run_time=1
        )
        
        # Show tagline
        tagline_group.move_to(ORIGIN)
        self.play(
            FadeIn(bg_rect, scale=0.8),
            Write(tagline[0]),
            run_time=1
        )
        self.play(Write(tagline[1]), run_time=0.7)
        self.play(Write(tagline[2]), run_time=0.7)
        self.wait(1)
        
        # Transition out
        self.play(
            FadeOut(tagline_group),
            run_time=0.8
        )
        self.wait(0.3)


class LessonTitle(Scene):
    """Lesson title and introduction - Scene 1 (1 min)"""
    
    def construct(self):
        # Logo in corner
        logo = Text("Skutopia Academy", font_size=24, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Grade and section
        grade_box = Rectangle(
            width=2.5, height=0.8,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=1,
            stroke_width=0
        )
        grade_box.to_corner(UR, buff=0.3)
        grade_text = Text("Grade 10", font_size=28, weight=BOLD, color=SKUTOPIA_WHITE)
        grade_text.move_to(grade_box)
        grade_group = VGroup(grade_box, grade_text)
        
        self.play(FadeIn(grade_group))
        
        # Welcome message
        welcome = Text(
            "Hello, and welcome to today's English lesson!",
            font_size=36,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        welcome.shift(UP * 2.2)
        
        self.play(Write(welcome), run_time=1.5)
        self.wait(1)
        
        # Main title - Lesson 1
        lesson_num = Text("Lesson 1:", font_size=44, color=SKUTOPIA_YELLOW, weight=BOLD)
        title = Text(
            "Giving Directions",
            font_size=56,
            weight=BOLD,
            color=SKUTOPIA_GREEN
        )
        title_group = VGroup(lesson_num, title).arrange(DOWN, buff=0.3)
        title_group.shift(UP * 0.5)
        
        self.play(
            FadeOut(welcome, shift=UP * 0.5),
            run_time=0.5
        )
        self.play(
            Write(lesson_num),
            Write(title),
            run_time=1.5
        )
        self.wait(1)
        
        # Scenario box
        scenario_bg = RoundedRectangle(
            width=11, height=2.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.2,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        scenario_bg.shift(UP * 0.3)
        
        scenario_title = Text(
            "Imagine this:",
            font_size=28,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        
        scenario_text = Text(
            'You meet a visitor in Lusaka, and they ask:\n"Excuse me, how can I get to the National Heroes Stadium?"',
            font_size=22,
            color=BLACK,
            line_spacing=1.2
        )
        
        scenario_content = VGroup(scenario_title, scenario_text).arrange(DOWN, buff=0.2)
        scenario_content.move_to(scenario_bg)
        
        self.play(
            FadeOut(title_group, shift=UP * 0.5),
            run_time=0.6
        )
        self.play(
            Create(scenario_bg),
            Write(scenario_content),
            run_time=2
        )
        self.wait(0.6)

        # Move scenario slightly up to make room for character animation
        self.play(
            scenario_bg.animate.shift(UP * 0.4),
            scenario_content.animate.shift(UP * 0.4),
            run_time=0.6
        )

        # Create simple professional cartoon characters
        def make_person(primary_color="#2D3E50", accent="#8E44AD"):
            head = Circle(radius=0.18, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            shirt = RoundedRectangle(width=0.6, height=0.5, corner_radius=0.06, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            blazer = RoundedRectangle(width=0.65, height=0.55, corner_radius=0.06, fill_color=primary_color, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            pants = RoundedRectangle(width=0.5, height=0.45, corner_radius=0.05, fill_color=primary_color, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            tie = Polygon(
                np.array([0, 0.16, 0]),
                np.array([-0.05, 0.02, 0]),
                np.array([0, -0.16, 0]),
                np.array([0.05, 0.02, 0]),
                fill_color=accent, fill_opacity=1, stroke_color=BLACK, stroke_width=1.5
            )
            left_arm = Line(ORIGIN, np.array([-0.35, -0.1, 0]), stroke_color=BLACK, stroke_width=3)
            right_arm = Line(ORIGIN, np.array([0.35, -0.1, 0]), stroke_color=BLACK, stroke_width=3)
            legs = VGroup(
                Line(ORIGIN, np.array([-0.15, -0.5, 0]), stroke_color=BLACK, stroke_width=3),
                Line(ORIGIN, np.array([0.15, -0.5, 0]), stroke_color=BLACK, stroke_width=3)
            )
            torso = VGroup(shirt, blazer, tie).arrange(DOWN, buff=0)
            torso.move_to(ORIGIN)
            head.next_to(torso, UP, buff=0.06)
            left_arm.move_to(torso.get_center()).shift(LEFT * 0.05 + DOWN * 0.05)
            right_arm.move_to(torso.get_center()).shift(RIGHT * 0.05 + DOWN * 0.05)
            legs.next_to(torso, DOWN, buff=0.02)
            person = VGroup(head, torso, left_arm, right_arm, legs).scale(0.9)
            return person, left_arm, right_arm, head

        # Two different working professionals
        person_left, left_l_arm, left_r_arm, left_head = make_person(primary_color="#2C3E50", accent="#E74C3C")
        person_right, right_l_arm, right_r_arm, right_head = make_person(primary_color="#27AE60", accent="#2980B9")

        ground_y = -2.2
        person_left.move_to(np.array([-6.5, ground_y, 0])).scale(0.8)
        person_right.move_to(np.array([6.5, ground_y, 0])).scale(0.8)

        self.add(person_left, person_right)

        meet_x = 0
        meet_point_left = np.array([meet_x - 0.4, ground_y, 0])
        meet_point_right = np.array([meet_x + 0.4, ground_y, 0])

        # Thought cloud for the left person (confused, no text)
        cloud_main = Circle(radius=0.35, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        cloud_puff1 = Circle(radius=0.22, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2).next_to(cloud_main, LEFT, buff=-0.05)
        cloud_puff2 = Circle(radius=0.18, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2).next_to(cloud_main, RIGHT, buff=-0.05)
        cloud_tail1 = Circle(radius=0.07, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        cloud_tail2 = Circle(radius=0.05, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        thought_cloud = VGroup(cloud_main, cloud_puff1, cloud_puff2, cloud_tail1, cloud_tail2).scale(0.85)
        thought_cloud.move_to(person_left.get_center() + UP * 1.1 + LEFT * 0.6)
        cloud_tail1.move_to(person_left.get_center() + UP * 0.7 + RIGHT * 0.05)
        cloud_tail2.move_to(person_left.get_center() + UP * 0.5 + LEFT * 0.05)
        thought_cloud.set_opacity(0)

        self.add(thought_cloud)

        # Walk-in animations
        self.play(
            person_left.animate.move_to(meet_point_left),
            person_right.animate.move_to(meet_point_right),
            run_time=1.4
        )

        # Ensure cloud is docked to left person after meeting and follows subsequently
        def _dock_cloud(_m):
            _m.move_to(person_left.get_center() + UP * 1.1 + LEFT * 0.6)
        thought_cloud.add_updater(_dock_cloud)

        # Left person scratches head, thought cloud appears
        scratch_pivot = left_head.get_right() + RIGHT * 0.02 + DOWN * 0.02
        self.play(
            Rotate(left_r_arm, angle=-PI / 6, about_point=scratch_pivot),
            thought_cloud.animate.set_opacity(1),
            run_time=0.8
        )
        self.wait(0.6)

        # Gentle idle move to suggest conversation
        self.play(
            person_left.animate.shift(UP * 0.05),
            person_right.animate.shift(DOWN * 0.05),
            run_time=0.4
        )
        self.play(
            person_left.animate.shift(DOWN * 0.05),
            person_right.animate.shift(UP * 0.05),
            run_time=0.4
        )
        
        # What would you say?
        question = Text(
            "What would you say?",
            font_size=32,
            color=SKUTOPIA_GREEN,
            weight=BOLD,
            slant=ITALIC
        )
        question.shift(DOWN * 2.2)

        # Move characters slightly to the right so they don't block the text
        self.play(
            FadeIn(question, shift=UP * 0.3),
            VGroup(person_left, person_right).animate.shift(RIGHT * 3.5),
            run_time=1.0
        )
        self.wait(2)
        
        # Transition message
        transition = Text(
            "Let's learn how to give directions!",
            font_size=36,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        transition.move_to(ORIGIN)

        self.play(
            FadeOut(scenario_bg),
            FadeOut(scenario_content),
            FadeOut(question),
            run_time=0.6
        )
        thought_cloud.clear_updaters()
        self.play(
            FadeOut(person_left),
            FadeOut(person_right),
            FadeOut(thought_cloud),
            run_time=0.6
        )
        self.play(Write(transition), run_time=1.2)
        self.wait(1.5)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8)


class GivingDirections(Scene):
    """Scene 2: Real-Life Example with Lusaka Map (2 min)"""
    
    def construct(self):
        # Logo
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Section title
        section_title = Text(
            "Real-Life Example",
            font_size=44,
            weight=BOLD,
            color=SKUTOPIA_GREEN
        )
        section_title.to_edge(UP, buff=0.6)
        
        self.play(Write(section_title))
        self.wait(0.5)
        
        # "Look at this map" instruction
        instruction = Text(
            "Look at this map:",
            font_size=28,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        instruction.next_to(section_title, DOWN, buff=0.3)
        self.play(Write(instruction))
        self.wait(0.8)
        
        # Fade out instruction to make room for map
        self.play(FadeOut(instruction), run_time=0.5)
        
        # Create simple road map with Great East Road (horizontal)
        # Split into two parts to hide the section below roundabout
        great_east_road_left = Line(LEFT * 5, LEFT * 0.5, color="#666666", stroke_width=12)
        great_east_road_left.shift(DOWN * 0.5)
        great_east_road_right = Line(RIGHT * 0.5, RIGHT * 5, color="#666666", stroke_width=12)
        great_east_road_right.shift(DOWN * 0.5)
        
        # Road label
        road_label = Text("Great East Road", font_size=20, color=SKUTOPIA_GREEN, weight=BOLD)
        road_label.next_to(great_east_road_left, DOWN, buff=0.3)
        
        # Draw road
        self.play(Create(great_east_road_left), Create(great_east_road_right), run_time=1)
        self.play(Write(road_label), run_time=0.6)
        self.wait(0.5)
        
        # Place locations along Great East Road
        # Manda Hill Mall - left
        manda_hill = RoundedRectangle(
            width=1.8, height=1.2,
            corner_radius=0.1,
            fill_color="#4A90E2",
            fill_opacity=0.9,
            stroke_color=WHITE,
            stroke_width=3
        )
        manda_hill.shift(LEFT * 3.5 + UP * 0.8)
        manda_text = Text("Manda Hill\nMall", font_size=16, color=WHITE, weight=BOLD, line_spacing=0.8)
        manda_text.move_to(manda_hill)
        
        # Roundabout - center
        roundabout = Circle(radius=0.4, fill_color="#888888", fill_opacity=0.8, stroke_color=WHITE, stroke_width=3)
        roundabout.shift(DOWN * 0.5)
        roundabout_text = Text("Roundabout", font_size=14, color=SKUTOPIA_GREEN, weight=BOLD)
        roundabout_text.next_to(roundabout, DOWN, buff=0.5)
        
        # Shopping Complex - right of roundabout
        shopping = RoundedRectangle(
            width=1.6, height=1.0,
            corner_radius=0.1,
            fill_color="#E67E22",
            fill_opacity=0.9,
            stroke_color=WHITE,
            stroke_width=3
        )
        shopping.shift(RIGHT * 2.5 + UP * 0.8)
        shopping_text = Text("Shopping\nComplex", font_size=14, color=WHITE, weight=BOLD, line_spacing=0.8)
        shopping_text.move_to(shopping)
        
        # Heroes Stadium - far right
        stadium = RoundedRectangle(
            width=1.8, height=1.2,
            corner_radius=0.1,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_color=WHITE,
            stroke_width=3
        )
        stadium.shift(RIGHT * 4.5 + UP * 0.8)
        stadium_text = Text("Heroes\nStadium", font_size=16, color=WHITE, weight=BOLD, line_spacing=0.8)
        stadium_text.move_to(stadium)
        
        # Animate locations appearing with labels
        self.play(
            FadeIn(manda_hill), Write(manda_text),
            run_time=0.8
        )
        self.play(
            FadeIn(roundabout), Write(roundabout_text),
            run_time=0.8
        )
        self.play(
            FadeIn(shopping), Write(shopping_text),
            run_time=0.8
        )
        self.play(
            FadeIn(stadium), Write(stadium_text),
            run_time=0.8
        )
        self.wait(1)
        
        # Scenario text
        scenario = Text(
            "Your friend wants to go from Manda Hill to Heroes Stadium.",
            font_size=22,
            color=BLACK,
            weight=BOLD
        )
        scenario.to_edge(UP, buff=1.5)
        self.play(Write(scenario), run_time=1.5)
        self.wait(1)
        
        # Directions appear step by step
        direction_box = RoundedRectangle(
            width=10, height=2.5,
            corner_radius=0.15,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.2,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        direction_box.next_to(roundabout_text, DOWN, buff=0.3)
        
        dir1 = Text('"Go straight along Great East Road."', font_size=20, color=BLACK)
        dir2 = Text('"Turn left at the roundabout."', font_size=20, color=BLACK)
        dir3 = Text('"Continue past the shopping complex until you reach"', font_size=18, color=BLACK)
        dir4 = Text('"the stadium on your right."', font_size=18, color=BLACK)
        
        directions = VGroup(dir1, dir2, dir3, dir4).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        directions.move_to(direction_box)
        
        self.play(Create(direction_box))
        self.wait(0.2)
        
        # Animate path as each direction is given using a traveler dot
        road_level = great_east_road_left.get_center()[1]
        start_point = manda_hill.get_bottom() + DOWN * 0.1
        join_point = np.array([start_point[0], road_level, 0])
        roundabout_entry = roundabout.get_left()
        roundabout_exit = roundabout.get_right()
        approach_point = np.array([stadium.get_bottom()[0], roundabout_exit[1], 0])
        final_target = stadium.get_bottom()
        
        traveler = Dot(color=SKUTOPIA_YELLOW).scale(0.8).move_to(start_point)
        path_trace = TracedPath(traveler.get_center, stroke_color=SKUTOPIA_GREEN, stroke_width=6)
        self.add(path_trace, traveler)
        
        vertical_path = Line(start_point, join_point)
        horizontal_path = Line(join_point, roundabout_entry)
        
        self.play(Write(dir1), run_time=1.2)
        self.play(MoveAlongPath(traveler, vertical_path), run_time=0.6)
        self.play(MoveAlongPath(traveler, horizontal_path), run_time=0.8)
        self.wait(0.4)
        
        # Turn around the roundabout (half-circle path)
        roundabout_arc = ArcBetweenPoints(roundabout_entry, roundabout_exit, angle=PI)
        self.play(Write(dir2), run_time=1.2)
        self.play(MoveAlongPath(traveler, roundabout_arc), run_time=1.2)
        self.wait(0.4)
        
        # Continue straight then turn right toward the stadium
        road_segment = Line(roundabout_exit, approach_point)
        final_turn = Line(approach_point, final_target)
        
        self.play(Write(dir3), run_time=1)
        self.play(MoveAlongPath(traveler, road_segment), run_time=1)
        self.play(Write(dir4), run_time=0.8)
        self.play(MoveAlongPath(traveler, final_turn), run_time=0.7)
        self.wait(0.5)
        
        # Highlight stadium
        stadium_highlight = stadium.copy().set_stroke(SKUTOPIA_YELLOW, width=6)
        self.play(ShowPassingFlash(stadium_highlight, time_width=0.8), run_time=1.5)
        self.wait(1.5)
        
        # Key learning point
        map_elements = [
            great_east_road_left,
            great_east_road_right,
            road_label,
            manda_hill,
            manda_text,
            roundabout,
            roundabout_text,
            shopping,
            shopping_text,
            stadium,
            stadium_text,
            traveler,
            path_trace,
        ]

        self.play(
            FadeOut(scenario),
            FadeOut(direction_box),
            FadeOut(directions),
            *[FadeOut(mob) for mob in map_elements],
            run_time=0.8
        )
        
        learning_box = RoundedRectangle(
            width=12, height=2.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        learning_box.move_to(ORIGIN)
        
        learning_title = Text("Key Points:", font_size=28, color=SKUTOPIA_YELLOW, weight=BOLD)
        learning_points = VGroup(
            Text("• Start with a starting point", font_size=20, color=WHITE),
            Text("• Describe turns clearly", font_size=20, color=WHITE),
            Text("• Mention landmarks (post office, bank, petrol station)", font_size=18, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        learning_content = VGroup(learning_title, learning_points).arrange(DOWN, buff=0.4)
        learning_content.move_to(learning_box)
        
        self.play(FadeIn(learning_box), Write(learning_content), run_time=2)
        self.wait(3)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.8)


class DirectionVocabulary(Scene):
    """Scene 3: Key Words (2 min)"""
    
    def construct(self):
        # Logo
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Title
        title = Text(
            "Key Words for Giving Directions",
            font_size=40,
            weight=BOLD,
            color=SKUTOPIA_GREEN
        )
        title.to_edge(UP, buff=0.6)
        self.play(Write(title))
        self.wait(0.5)
        
        # Vocabulary list - all 10 words from narration
        vocab_words = [
            ("Straight ahead", "continue in the same direction"),
            ("Turn left", "move to the road on your left side"),
            ("Turn right", "move to the road on your right side"),
            ("Cross the road", "go from one side to the other"),
            ("Next to", "very close to something"),
            ("Opposite", "directly across from something"),
            ("Behind", "at the back of something"),
            ("In front of", "before or ahead of something"),
            ("Near", "close to something, not far away"),
            ("Between", "in the middle of two places")
        ]
        
        # Create cards for first 5 words
        cards_group1 = VGroup()
        for i, (word, meaning) in enumerate(vocab_words[:5]):
            card_bg = RoundedRectangle(
                width=11, height=0.9,
                corner_radius=0.1,
                fill_color=SKUTOPIA_YELLOW if i % 2 == 0 else SKUTOPIA_GREEN,
                fill_opacity=0.15,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            
            arrow = Text("▶", font_size=20, color=SKUTOPIA_GREEN, weight=BOLD)
            word_text = Text(word, font_size=22, color=SKUTOPIA_GREEN, weight=BOLD)
            meaning_text = Text(meaning, font_size=18, color=BLACK)
            
            content = VGroup(arrow, word_text, meaning_text).arrange(RIGHT, buff=0.3)
            content.move_to(card_bg)
            
            card = VGroup(card_bg, content)
            cards_group1.add(card)
        
        cards_group1.arrange(DOWN, buff=0.15)
        cards_group1.next_to(title, DOWN, buff=0.6)
        
        # Animate first 5 cards
        for card in cards_group1:
            self.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.5)
            self.wait(0.3)
        
        self.wait(1.5)
        
        # Fade out first group
        self.play(FadeOut(cards_group1), run_time=0.6)
        
        # Create cards for remaining 5 words
        cards_group2 = VGroup()
        for i, (word, meaning) in enumerate(vocab_words[5:]):
            card_bg = RoundedRectangle(
                width=11, height=0.9,
                corner_radius=0.1,
                fill_color=SKUTOPIA_YELLOW if i % 2 == 0 else SKUTOPIA_GREEN,
                fill_opacity=0.15,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            
            arrow = Text("▶", font_size=20, color=SKUTOPIA_GREEN, weight=BOLD)
            word_text = Text(word, font_size=22, color=SKUTOPIA_GREEN, weight=BOLD)
            meaning_text = Text(meaning, font_size=18, color=BLACK)
            
            content = VGroup(arrow, word_text, meaning_text).arrange(RIGHT, buff=0.3)
            content.move_to(card_bg)
            
            card = VGroup(card_bg, content)
            cards_group2.add(card)
        
        cards_group2.arrange(DOWN, buff=0.15)
        cards_group2.next_to(title, DOWN, buff=0.6)
        
        # Animate remaining 5 cards
        for card in cards_group2:
            self.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.5)
            self.wait(0.3)
        
        self.wait(1.5)
        
        # Fade out second group
        self.play(FadeOut(cards_group2), run_time=0.6)
        
        # Politeness section
        politeness_title = Text(
            "Remember: Use Polite Language!",
            font_size=36,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        politeness_title.shift(UP * 1.5)
        self.play(Write(politeness_title))
        self.wait(0.8)
        
        # Examples of polite vs direct
        example_box = RoundedRectangle(
            width=11, height=3.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.2,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        example_box.shift(DOWN * 0.5)
        
        direct = Text('Instead of: "Turn left!"', font_size=24, color="#E74C3C", weight=BOLD)
        polite1 = Text('Say: "Please turn left after the bank."', font_size=24, color=SKUTOPIA_GREEN, slant=ITALIC)
        or_text = Text("or", font_size=20, color=BLACK)
        polite2 = Text('"Could you go straight and take the second right?"', font_size=22, color=SKUTOPIA_GREEN, slant=ITALIC)
        
        examples = VGroup(direct, polite1, or_text, polite2).arrange(DOWN, buff=0.4)
        examples.move_to(example_box)
        
        self.play(Create(example_box))
        self.play(Write(direct), run_time=1)
        self.wait(0.8)
        self.play(Write(polite1), run_time=1.2)
        self.wait(0.8)
        self.play(Write(or_text), run_time=0.4)
        self.play(Write(polite2), run_time=1.2)
        self.wait(2)
        
        # Final message
        final_msg = Text(
            "Politeness makes your directions friendly and respectful!",
            font_size=24,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        final_msg.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(final_msg, shift=UP * 0.3))
        self.wait(2)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.8)

class ActivityPrompt (Scene):
    """Scene 4: Your Turn - Student Practice (1 min)"""
    
    def construct(self):
        # Logo
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Title
        title = Text(
            "Your Turn!",
            font_size=52,
            weight=BOLD,
            color=SKUTOPIA_YELLOW
        )
        title.shift(UP * 3)
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        
        # Activity instruction box
        activity_bg = RoundedRectangle(
            width=12, height=3.0,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        activity_bg.shift(UP * 1.0)
        
        activity_title = Text(
            "Practice Activity",
            font_size=32,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        
        scenario = Text(
            'Imagine your classmate asks you:\n"Excuse me, how can I get from the school\nto the nearest market?"',
            font_size=24,
            color=WHITE,
            line_spacing=1.3
        )
        
        activity_content = VGroup(activity_title, scenario).arrange(DOWN, buff=0.5)
        activity_content.move_to(activity_bg)
        
        self.play(FadeIn(activity_bg, scale=0.95))
        self.play(Write(activity_content), run_time=2)
        self.wait(2)
        
        # Instructions
        instruction_box = RoundedRectangle(
            width=12, height=2.5,
            corner_radius=0.15,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.3,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        instruction_box.shift(DOWN * 2.3)
        
        inst_title = Text("Instructions:", font_size=26, color=SKUTOPIA_GREEN, weight=BOLD)
        inst_text = VGroup(
            Text("1. Pause the video", font_size=22, color=BLACK),
            Text("2. Take one minute to give your directions aloud", font_size=22, color=BLACK),
            Text("3. Use at least 3 words: left, right, straight ahead, near, opposite, between", font_size=18, color=BLACK)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        
        instructions = VGroup(inst_title, inst_text).arrange(DOWN, buff=0.3)
        instructions.move_to(instruction_box)
        
        self.play(Create(instruction_box))
        self.play(Write(instructions), run_time=2)
        self.wait(3)
        
        # Pause indicator (moved up to leave room for animation)
        pause_text = Text(
            "[Pause for 10 seconds]",
            font_size=28,
            color=SKUTOPIA_YELLOW,
            slant=ITALIC,
            weight=BOLD
        )
        pause_text.next_to(title, DOWN, buff=0.3)
        
        # Transition out to make space for the classroom animation
        self.play(
            FadeOut(activity_bg),
            FadeOut(activity_content),
            FadeOut(instruction_box),
            FadeOut(instructions),
            run_time=0.6
        )
        
        # Simple classroom setting (desk and floor line)
        floor = Line(LEFT * 7, RIGHT * 7, stroke_color=BLACK, stroke_width=2)
        floor.shift(DOWN * 2.6)
        desk_left = RoundedRectangle(width=2.6, height=0.8, corner_radius=0.06, fill_color="#DDDDDD", fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        desk_right = desk_left.copy()
        desk_left.move_to(np.array([-4.8, -1.4, 0]))
        desk_right.move_to(np.array([-2.0, -1.4, 0]))
        self.play(FadeIn(floor, shift=UP * 0.1), FadeIn(desk_left), FadeIn(desk_right), run_time=0.6)
        
        # Reuse the same character style
        def make_person(primary_color="#2D3E50", accent="#8E44AD"):
            head = Circle(radius=0.18, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            shirt = RoundedRectangle(width=0.6, height=0.5, corner_radius=0.06, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            blazer = RoundedRectangle(width=0.65, height=0.55, corner_radius=0.06, fill_color=primary_color, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            pants = RoundedRectangle(width=0.5, height=0.45, corner_radius=0.05, fill_color=primary_color, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
            tie = Polygon(
                np.array([0, 0.16, 0]),
                np.array([-0.05, 0.02, 0]),
                np.array([0, -0.16, 0]),
                np.array([0.05, 0.02, 0]),
                fill_color=accent, fill_opacity=1, stroke_color=BLACK, stroke_width=1.5
            )
            left_arm = Line(ORIGIN, np.array([-0.35, -0.1, 0]), stroke_color=BLACK, stroke_width=3)
            right_arm = Line(ORIGIN, np.array([0.35, -0.1, 0]), stroke_color=BLACK, stroke_width=3)
            legs = VGroup(
                Line(ORIGIN, np.array([-0.15, -0.5, 0]), stroke_color=BLACK, stroke_width=3),
                Line(ORIGIN, np.array([0.15, -0.5, 0]), stroke_color=BLACK, stroke_width=3)
            )
            torso = VGroup(shirt, blazer, tie).arrange(DOWN, buff=0)
            torso.move_to(ORIGIN)
            head.next_to(torso, UP, buff=0.06)
            left_arm.move_to(torso.get_center()).shift(LEFT * 0.05 + DOWN * 0.05)
            right_arm.move_to(torso.get_center()).shift(RIGHT * 0.05 + DOWN * 0.05)
            legs.next_to(torso, DOWN, buff=0.02)
            person = VGroup(head, torso, left_arm, right_arm, legs).scale(0.85)
            return person, left_arm, right_arm, head, legs
        
        p_left, p_l_arm, p_r_arm, p_head, p_left_legs = make_person(primary_color="#2C3E50", accent="#E74C3C")
        p_right, r_l_arm, r_r_arm, r_head, p_right_legs = make_person(primary_color="#27AE60", accent="#2980B9")
        # Start far left as if seated behind desks
        base_y = -1.5
        p_left.move_to(np.array([-6.2, base_y, 0]))
        p_right.move_to(np.array([-4.0, base_y, 0]))
        # Hide legs while seated
        p_left_legs.set_opacity(0)
        p_right_legs.set_opacity(0)
        self.add(p_left, p_right)
        
        # Small thought cloud (no text) to indicate a question first
        c_main = Circle(radius=0.32, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        c_p1 = Circle(radius=0.2, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2).next_to(c_main, LEFT, buff=-0.04)
        c_p2 = Circle(radius=0.16, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2).next_to(c_main, RIGHT, buff=-0.04)
        c_t1 = Circle(radius=0.06, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        c_t2 = Circle(radius=0.05, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        cloud_small = VGroup(c_main, c_p1, c_p2, c_t1, c_t2).scale(0.9)
        cloud_small.move_to(p_left.get_center() + UP * 1.0 + RIGHT * 0.4)
        c_t1.move_to(p_left.get_center() + UP * 0.65 + RIGHT * 0.05)
        c_t2.move_to(p_left.get_center() + UP * 0.48 + LEFT * 0.04)
        cloud_small.set_opacity(0)
        self.add(cloud_small)
        
        # Show pause text and initial small cloud, scratch head
        self.play(FadeIn(pause_text))
        scratch_pivot_ap = p_head.get_right() + RIGHT * 0.02 + DOWN * 0.02
        self.play(
            Rotate(p_r_arm, angle=-PI / 6, about_point=scratch_pivot_ap),
            cloud_small.animate.set_opacity(1),
            run_time=0.9
        )
        self.wait(0.6)
        
        # Replace with bigger cloud containing text: "Lets go i'll show you the way"
        cloud_big_main = Circle(radius=0.75, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        cloud_big_p1 = Circle(radius=0.42, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2).next_to(cloud_big_main, LEFT, buff=-0.06)
        cloud_big_p2 = Circle(radius=0.34, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2).next_to(cloud_big_main, RIGHT, buff=-0.06)
        cloud_big_t1 = Circle(radius=0.09, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        cloud_big_t2 = Circle(radius=0.07, fill_color=WHITE, fill_opacity=1, stroke_color=BLACK, stroke_width=2)
        cloud_text = Text("Lets go i'll show you the way", font_size=20, color=BLACK)
        cloud_big = VGroup(cloud_big_main, cloud_big_p1, cloud_big_p2, cloud_big_t1, cloud_big_t2)
        cloud_with_text = VGroup(cloud_big, cloud_text)
        cloud_with_text.move_to(p_left.get_center() + UP * 1.2 + RIGHT * 0.8)
        cloud_text.move_to(cloud_big_main)
        cloud_big_t1.move_to(p_left.get_center() + UP * 0.8 + RIGHT * 0.12)
        cloud_big_t2.move_to(p_left.get_center() + UP * 0.6 + RIGHT * 0.02)
        cloud_with_text.set_opacity(0)
        self.add(cloud_with_text)
        
        # Updater to dock big cloud to left person during walking
        def _dock_big_cloud(m):
            m.move_to(p_left.get_center() + UP * 1.2 + RIGHT * 0.8)
            cloud_text.move_to(cloud_big_main)
            cloud_big_t1.move_to(p_left.get_center() + UP * 0.8 + RIGHT * 0.12)
            cloud_big_t2.move_to(p_left.get_center() + UP * 0.6 + RIGHT * 0.02)
        cloud_with_text.add_updater(_dock_big_cloud)
        
        # Transition from small to big cloud and stand up
        self.play(
            cloud_small.animate.set_opacity(0),
            cloud_with_text.animate.set_opacity(1),
            p_left.animate.shift(UP * 0.25),
            p_right.animate.shift(UP * 0.25),
            run_time=1.2
        )
        # Reveal legs when standing
        p_left_legs.set_opacity(1)
        p_right_legs.set_opacity(1)
        
        # Walk left-to-right during the 10-second pause
        walkers = VGroup(p_left, p_right, cloud_with_text)
        self.play(
            walkers.animate.shift(RIGHT * 12),
            run_time=10,
            rate_func=linear
        )
        
        # Clean up classroom and pause text
        cloud_with_text.clear_updaters()
        self.play(FadeOut(pause_text), FadeOut(cloud_small), FadeOut(cloud_with_text), FadeOut(p_left), FadeOut(p_right), FadeOut(desk_left), FadeOut(desk_right), FadeOut(floor), run_time=0.6)
        
        # Encouragement
        encouragement = Text(
            "Great! Practicing out loud helps you\nspeak more confidently.",
            font_size=32,
            color=SKUTOPIA_GREEN,
            weight=BOLD,
            line_spacing=1.3
        )
        encouragement.move_to(ORIGIN)
        
        self.play(Write(encouragement), run_time=2)
        self.wait(2.5)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8)


# ============================================================================
# LESSON 2: GIVING INSTRUCTIONS
# ============================================================================

class LessonTitle2(Scene):
    """Lesson 2 - Scene 1: Introduction (1 min)"""
    
    def construct(self):
        # Logo
        logo = Text("Skutopia Academy", font_size=24, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Grade box
        grade_box = Rectangle(
            width=2.5, height=0.8,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=1,
            stroke_width=0
        )
        grade_box.to_corner(UR, buff=0.3)
        grade_text = Text("Grade 10", font_size=28, weight=BOLD, color=SKUTOPIA_WHITE)
        grade_text.move_to(grade_box)
        grade_group = VGroup(grade_box, grade_text)
        self.play(FadeIn(grade_group))
        
        # Welcome back message
        welcome = Text(
            "Welcome back to Skutopia Academy Learning!",
            font_size=36,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        welcome.shift(UP * 2.2)
        self.play(Write(welcome), run_time=1.5)
        self.wait(1)
        
        # Previous lesson recap
        recap_bg = RoundedRectangle(
            width=11, height=1.8,
            corner_radius=0.15,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.2,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        recap_bg.shift(UP * 0.5)
        
        recap_text = Text(
            "In our previous lesson, we learned how to give directions —\nguiding someone from one place to another.",
            font_size=22,
            color=BLACK,
            line_spacing=1.2
        )
        recap_text.move_to(recap_bg)
        
        self.play(FadeOut(welcome, shift=UP * 0.5), run_time=0.5)
        self.play(Create(recap_bg), Write(recap_text), run_time=2)
        self.wait(1.5)
        
        # Today's lesson
        self.play(FadeOut(recap_bg), FadeOut(recap_text), run_time=0.6)
        
        lesson_num = Text("Lesson 2:", font_size=44, color=SKUTOPIA_YELLOW, weight=BOLD)
        title = Text(
            "Giving Instructions",
            font_size=56,
            weight=BOLD,
            color=SKUTOPIA_GREEN
        )
        title_group = VGroup(lesson_num, title).arrange(DOWN, buff=0.3)
        title_group.shift(UP * 1)
        
        self.play(Write(lesson_num), Write(title), run_time=1.5)
        self.wait(1)

        # Explanation box
        explain_bg = RoundedRectangle(
            width=11, height=2.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        explain_bg.shift(DOWN * 1.5)
        
        explain_text = Text(
            "Today, we'll learn how to give instructions —\nexplaining how to do something, step by step.",
            font_size=24,
            color=WHITE,
            line_spacing=1.3
        )
        explain_text.move_to(explain_bg)

        self.play(
            FadeOut(lesson_num, shift=UP * 0.5),
            FadeOut(title, shift=UP * 0.5),
            run_time=0.6
        )

        self.play(FadeIn(explain_bg, scale=0.95), Write(explain_text), run_time=2)
        self.wait(2)
        
        # Usefulness examples
        self.play(FadeOut(explain_bg), FadeOut(explain_text), run_time=0.6)
        
        use_title = Text(
            "Giving instructions is a very useful skill:",
            font_size=28,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        use_title.shift(UP * 1.8)
        
        examples = VGroup(
            Text("• When you teach someone how to cook", font_size=24, color=BLACK),
            Text("• When you show how to use a phone", font_size=24, color=BLACK),
            Text("• When you explain how to play a game", font_size=24, color=BLACK)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        examples.shift(DOWN * 0.2)
        
        self.play(Write(use_title), run_time=1.2)
        self.wait(0.5)
        for example in examples:
            self.play(FadeIn(example, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(0.4)
        
        self.wait(1.5)
        
        # Transition
        transition = Text(
            "Let's find out how to give clear and polite instructions!",
            font_size=32,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        transition.to_edge(DOWN, buff=1)
        
        self.play(FadeIn(transition, shift=UP * 0.3))
        self.wait(2)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8)


class GivingInstructions(Scene):
    """Lesson 2 - Scene 2: Real-Life Example (2 min)"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        title = Text("Real-Life Example", font_size=44, weight=BOLD, color=SKUTOPIA_GREEN)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title))
        self.wait(0.5)
        
        # Scenario introduction
        scenario_text = Text(
            "Let's imagine you are showing a friend\nhow to prepare Nshima, Zambia's favorite meal.",
            font_size=24,
            color=BLACK,
            line_spacing=1.2,
            weight=BOLD
        )
        scenario_text.next_to(title, DOWN, buff=0.5)
        self.play(Write(scenario_text), run_time=2)
        self.wait(1.5)
        
        # Key point about clear instructions
        self.play(FadeOut(scenario_text), run_time=0.5)
        
        key_point = Text(
            "To give good instructions, you must tell\nthe steps clearly and in the right order.",
            font_size=26,
            color=SKUTOPIA_GREEN,
            line_spacing=1.2,
            weight=BOLD
        )
        key_point.shift(UP * 2)
        self.play(Write(key_point), run_time=2)
        self.wait(1.5)
        
        # Step-by-step instructions with sequence words
        steps = [
            ("First", "boil some water in a pot.", "💧"),
            ("Next", "add a little mealie-meal and stir.", "🥄"),
            ("Then", "add more mealie-meal and keep stirring\nuntil it becomes thick.", "🥄"),
            ("Finally", "cover the pot and let it cook\nfor a few minutes.", "⏱️")
        ]
        
        # Display instructions in a 2x2 grid beneath the key point
        grid_positions = [(-3.4, 0.5), (3.4, 0.5), (-3.4, -1.3), (3.4, -1.3)]
        all_instructions = []

        for i, (seq_word, instruction, emoji) in enumerate(steps):
            inst_bg = RoundedRectangle(
                width=5.6, height=1.6,
                corner_radius=0.15,
                fill_color=SKUTOPIA_YELLOW if i % 2 == 0 else SKUTOPIA_GREEN,
                fill_opacity=0.3,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            inst_bg.move_to(np.array([grid_positions[i][0], grid_positions[i][1], 0]))

            emoji_text = Text(emoji, font_size=32)
            seq_text = Text(seq_word.upper(), font_size=26, weight=BOLD, color=SKUTOPIA_GREEN)
            inst_text = Text(instruction, font_size=20, color=BLACK, line_spacing=1.2)

            text_group = VGroup(seq_text, inst_text).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            card_content = VGroup(emoji_text, text_group).arrange(RIGHT, buff=0.35)
            card_content.move_to(inst_bg)

            card = VGroup(inst_bg, card_content)

            self.play(FadeIn(card, shift=RIGHT * 0.3), run_time=1)
            self.wait(1.0)
            all_instructions.append(card)
        
        # Highlight each step sequentially to reinforce the order
        for card in all_instructions:
            highlight = SurroundingRectangle(card, color=SKUTOPIA_YELLOW, buff=0.25, stroke_width=6)
            self.play(Create(highlight), run_time=0.4)
            self.wait(0.6)
            self.play(FadeOut(highlight), run_time=0.3)
        
        self.wait(1)

        # Fade out key point and instructions
        self.play(FadeOut(key_point), *[FadeOut(inst) for inst in all_instructions], run_time=0.6)
        
        # Sequence words emphasis with arrows
        sequence_title = Text(
            "Notice the sequence words:",
            font_size=28,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        sequence_title.shift(UP * 2)
        
        # Create arrow sequence: FIRST → NEXT → THEN → FINALLY
        arrow_sequence = VGroup()
        seq_words_only = ["FIRST", "NEXT", "THEN", "FINALLY"]
        
        for i, word in enumerate(seq_words_only):
            word_box = Rectangle(
                width=2, height=0.8,
                fill_color=SKUTOPIA_GREEN,
                fill_opacity=0.9,
                stroke_width=0
            )
            word_text = Text(word, font_size=20, color=WHITE, weight=BOLD)
            word_text.move_to(word_box)
            
            box_group = VGroup(word_box, word_text)
            arrow_sequence.add(box_group)
            
            if i < len(seq_words_only) - 1:
                arrow = Arrow(ORIGIN, RIGHT * 0.8, color=SKUTOPIA_YELLOW, stroke_width=6, buff=0)
                arrow_sequence.add(arrow)
        
        arrow_sequence.arrange(RIGHT, buff=0.2)
        arrow_sequence.shift(DOWN * 0.2)
        
        self.play(Write(sequence_title), run_time=1)
        self.wait(0.5)
        
        # Animate sequence appearing
        for element in arrow_sequence:
            self.play(FadeIn(element, scale=0.9), run_time=0.5)
            self.wait(0.3)
        
        self.wait(1.5)
        
        # Key message
        key_msg = Text(
            "These words help the listener follow\\nyour instructions easily.",
            font_size=24,
            color=SKUTOPIA_YELLOW,
            weight=BOLD,
            line_spacing=1.2
        )
        key_msg.to_edge(DOWN, buff=1)
        
        self.play(FadeIn(key_msg, shift=UP * 0.3))
        self.wait(2.5)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.8)


class VocabularyStructure(Scene):
    """Lesson 2 - Scene 3: Vocabulary & Structure (2 min)"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        title = Text("Key Phrases & Structure", font_size=40, weight=BOLD, color=SKUTOPIA_GREEN)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title))
        self.wait(0.5)
        
        # Imperative verbs introduction
        intro = Text(
            "When giving instructions, use imperative verbs —\nverbs that tell someone what to do.",
            font_size=24,
            color=BLACK,
            line_spacing=1.2,
            weight=BOLD
        )
        intro.shift(UP * 2)
        self.play(Write(intro), run_time=2)
        self.wait(1.5)
        
        # Examples of imperative verbs
        self.play(FadeOut(intro), run_time=0.5)
        
        examples_title = Text("Imperative Verbs:", font_size=32, color=SKUTOPIA_GREEN, weight=BOLD)
        examples_title.shift(UP * 2.2)
        
        verb_examples = [
            ("Boil", "the water."),
            ("Stir", "the porridge."),
            ("Add", "the salt."),
            ("Mix", "well.")
        ]
        
        verb_cards = VGroup()
        for verb, rest in verb_examples:
            card_bg = RoundedRectangle(
                width=10, height=0.8,
                corner_radius=0.1,
                fill_color=SKUTOPIA_YELLOW,
                fill_opacity=0.2,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            
            verb_text = Text(verb, font_size=26, color=SKUTOPIA_GREEN, weight=BOLD)
            rest_text = Text(rest, font_size=24, color=BLACK)
            
            sentence = VGroup(verb_text, rest_text).arrange(RIGHT, buff=0.3)
            sentence.move_to(card_bg)
            
            card = VGroup(card_bg, sentence)
            verb_cards.add(card)
        
        verb_cards.arrange(DOWN, buff=0.25)
        verb_cards.next_to(examples_title, DOWN, buff=0.6)
        
        self.play(Write(examples_title))
        for card in verb_cards:
            self.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.6)
            self.wait(0.4)
        
        self.wait(1.5)
        
        # Politeness note
        self.play(
            FadeOut(examples_title),
            FadeOut(verb_cards),
            run_time=0.6
        )
        
        polite_title = Text(
            "Make Your Tone Gentle:",
            font_size=32,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        polite_title.shift(UP * 2)
        
        polite_box = RoundedRectangle(
            width=11, height=3,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.15,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        polite_box.shift(DOWN * 0.3)
        
        direct = Text('Direct: "Boil the water."', font_size=24, color="#E74C3C")
        polite1 = Text('Polite: "Please boil the water."', font_size=24, color=SKUTOPIA_GREEN, slant=ITALIC)
        or_text = Text("or", font_size=20, color=BLACK)
        polite2 = Text('"Could you stir it slowly, please?"', font_size=22, color=SKUTOPIA_GREEN, slant=ITALIC)
        
        polite_examples = VGroup(direct, polite1, or_text, polite2).arrange(DOWN, buff=0.35)
        polite_examples.move_to(polite_box)
        
        self.play(Write(polite_title))
        self.play(Create(polite_box))
        self.play(Write(direct), run_time=0.8)
        self.wait(0.8)
        self.play(Write(polite1), run_time=1)
        self.wait(0.8)
        self.play(Write(or_text), run_time=0.3)
        self.play(Write(polite2), run_time=1)
        self.wait(2)
        
        # Sequence words section
        self.play(
            FadeOut(polite_title),
            FadeOut(polite_box),
            FadeOut(polite_examples),
            run_time=0.6
        )
        
        seq_title = Text(
            "Other Useful Sequence Words:",
            font_size=32,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        seq_title.shift(UP * 2)
        
        # Timeline visualization
        timeline = Line(LEFT * 5, RIGHT * 5, color=SKUTOPIA_GREEN, stroke_width=6)
        timeline.shift(DOWN * 0.5)
        
        sequence_words = [
            ("Before that", LEFT * 4),
            ("After that", LEFT * 1.5),
            ("Afterwards", RIGHT * 1),
            ("Meanwhile", RIGHT * 3.5),
            ("Finally", RIGHT * 5)
        ]
        
        self.play(Write(seq_title))
        self.play(Create(timeline), run_time=1)
        
        for word, pos in sequence_words:
            # Dot on timeline
            dot = Dot(color=SKUTOPIA_YELLOW, radius=0.12)
            dot.move_to(timeline.get_start() + pos + UP * 0)
            
            # Word label
            label = Text(word, font_size=18, color=SKUTOPIA_GREEN, weight=BOLD)
            label.next_to(dot, UP, buff=0.3)
            
            self.play(GrowFromCenter(dot), FadeIn(label, shift=DOWN * 0.2), run_time=0.6)
            self.wait(0.3)
        
        self.wait(1.5)
        
        # Final message
        final_msg = Text(
            "These words make your instructions flow naturally.",
            font_size=24,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        final_msg.to_edge(DOWN, buff=0.8)
        
        self.play(FadeIn(final_msg, shift=UP * 0.3))
        self.wait(2)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.8)


class PracticeActivity2(Scene):
    """Lesson 2 - Scene 4: Practice Activity (1-2 min)"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Title
        title = Text("Your Turn!", font_size=52, weight=BOLD, color=SKUTOPIA_YELLOW)
        title.shift(UP * 2.5)
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        
        # Activity scenario
        activity_bg = RoundedRectangle(
            width=12, height=3.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        activity_bg.shift(UP * 0.5)
        
        scenario = Text(
            "Imagine you are teaching your little brother\nor sister how to brush their teeth.",
            font_size=26,
            color=WHITE,
            line_spacing=1.3
        )
        
        question = Text(
            "What instructions would you give?",
            font_size=28,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        
        activity_content = VGroup(scenario, question).arrange(DOWN, buff=0.5)
        activity_content.move_to(activity_bg)
        
        self.play(FadeIn(activity_bg, scale=0.95))
        self.play(Write(activity_content), run_time=2)
        self.wait(2)
        
        # Instructions
        inst_box = RoundedRectangle(
            width=11, height=1.8,
            corner_radius=0.15,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.3,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        inst_box.to_edge(DOWN, buff=0.5)
        
        inst_text = Text(
            "Pause the video and say the steps out loud, one by one.\nUse words like: first, then, after that, and finally.",
            font_size=22,
            color=BLACK,
            line_spacing=1.2
        )
        inst_text.move_to(inst_box)
        
        self.play(Create(inst_box), Write(inst_text), run_time=1.5)
        self.wait(2)
        
        # Pause
        self.play(
            FadeOut(activity_bg),
            FadeOut(activity_content),
            FadeOut(inst_box),
            FadeOut(inst_text),
            run_time=0.6
        )
        
        pause_text = Text(
            "[Pause for 10 seconds]",
            font_size=28,
            color=SKUTOPIA_YELLOW,
            slant=ITALIC,
            weight=BOLD
        )
        pause_text.move_to(ORIGIN)
        self.play(FadeIn(pause_text))
        self.wait(10)
        self.play(FadeOut(pause_text))
        
        # Sample answer
        sample_title = Text(
            "Sample Answer:",
            font_size=36,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        sample_title.shift(UP * 2.5)
        
        # Toothbrush visual
        toothbrush = Text("🪥", font_size=64)
        toothbrush.shift(LEFT * 4 + UP * 0.5)
        
        toothpaste = Text("🦷", font_size=64)
        toothpaste.next_to(toothbrush, RIGHT, buff=0.5)
        
        self.play(Write(sample_title))
        self.play(FadeIn(toothbrush), FadeIn(toothpaste), run_time=0.8)
        self.wait(0.5)
        
        # Sample instructions
        sample_steps = [
            '"First, wet your toothbrush."',
            '"Next, put some toothpaste on it."',
            '"Then, brush your teeth in small circles."',
            '"Finally, rinse your mouth with clean water."'
        ]
        
        step_cards = VGroup()
        for i, step in enumerate(sample_steps):
            card_bg = RoundedRectangle(
                width=10, height=0.8,
                corner_radius=0.1,
                fill_color=SKUTOPIA_YELLOW if i % 2 == 0 else SKUTOPIA_GREEN,
                fill_opacity=0.2,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            
            step_text = Text(step, font_size=22, color=BLACK, slant=ITALIC)
            step_text.move_to(card_bg)
            
            card = VGroup(card_bg, step_text)
            step_cards.add(card)
        
        step_cards.arrange(DOWN, buff=0.2)
        step_cards.shift(DOWN * 0.8)
        
        for card in step_cards:
            self.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.8)
            self.wait(0.6)
        
        self.wait(1.5)
        
        # Conclusion message
        conclusion = Text(
            "That's how you give clear, step-by-step instructions!",
            font_size=26,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        conclusion.to_edge(DOWN, buff=0.6)
        
        self.play(FadeIn(conclusion, shift=UP * 0.3))
        self.wait(2)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8)


class Conclusion2(Scene):
    """Lesson 2 - Scene 5: Review & Reflection (1 min)"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Well done
        congrats = Text("Well Done!", font_size=56, weight=BOLD, color=SKUTOPIA_GREEN)
        congrats.shift(UP * 2.8)
        self.play(Write(congrats), run_time=1.2)
        self.wait(0.8)
        
        # Review box
        review_bg = RoundedRectangle(
            width=12, height=5,
            corner_radius=0.3,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.95,
            stroke_width=0
        )
        review_bg.shift(UP * 0.2)
        
        review_title = Text(
            "What We Learned Today:",
            font_size=32,
            weight=BOLD,
            color=SKUTOPIA_YELLOW
        )
        
        review_points = VGroup(
            Text("✔ Giving instructions means explaining how to do something.", font_size=22, color=WHITE),
            Text("✔ Always use imperative verbs — like mix, stir, add, boil.", font_size=22, color=WHITE),
            Text("✔ Use sequence words to keep your steps in order.", font_size=22, color=WHITE),
            Text("✔ Speak politely and clearly.", font_size=22, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        
        review_content = VGroup(review_title, review_points).arrange(DOWN, buff=0.6)
        review_content.move_to(review_bg)
        
        self.play(FadeIn(review_bg, scale=0.95))
        self.play(Write(review_title), run_time=1)
        self.wait(0.5)
        
        for point in review_points:
            self.play(FadeIn(point, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(0.3)
        
        self.wait(1.5)
        
        # Fade out review
        self.play(FadeOut(review_bg), FadeOut(review_content), run_time=0.8)
        
        # Next lesson teaser
        next_title = Text("Coming Next:", font_size=36, color=SKUTOPIA_YELLOW, weight=BOLD)
        next_title.shift(UP * 1.5)
        
        next_bg = RoundedRectangle(
            width=11, height=2.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        next_bg.shift(DOWN * 0.5)
        
        next_lesson = Text(
            "Lesson 3: Expressing Emotions",
            font_size=32,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        
        next_desc = Text(
            "Learn how to show feelings like happiness,\nsadness, or sympathy through your words and tone.",
            font_size=22,
            color=WHITE,
            line_spacing=1.2
        )
        
        next_content = VGroup(next_lesson, next_desc).arrange(DOWN, buff=0.4)
        next_content.move_to(next_bg)
        
        self.play(Write(next_title))
        self.play(FadeIn(next_bg, scale=0.95))
        self.play(Write(next_content), run_time=1.5)
        self.wait(2)
        
        # Final message
        final = Text(
            "See you there, and keep practicing your English every day!",
            font_size=26,
            color=SKUTOPIA_YELLOW,
            slant=ITALIC,
            weight=BOLD
        )
        final.to_edge(DOWN, buff=0.6)
        
        self.play(FadeIn(final, shift=UP * 0.3))
        self.wait(2.5)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.2)


# ============================================================================
# LESSON 3: EXPRESSING EMOTIONS
# ============================================================================

class LessonTitle3(Scene):
    """Lesson 3 - Scene 1: Introduction (1 min)"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=24, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Grade box
        grade_box = Rectangle(
            width=2.5, height=0.8,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=1,
            stroke_width=0
        )
        grade_box.to_corner(UR, buff=0.3)
        grade_text = Text("Grade 10", font_size=28, weight=BOLD, color=SKUTOPIA_WHITE)
        grade_text.move_to(grade_box)
        grade_group = VGroup(grade_box, grade_text)
        self.play(FadeIn(grade_group))
        
        # Welcome back
        welcome = Text(
            "Welcome back to Skutopia Learning!",
            font_size=36,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        welcome.shift(UP * 2.2)
        self.play(Write(welcome), run_time=1.5)
        self.wait(1)
        
        # Previous lesson recap
        recap = Text(
            "In our last lesson, we learned how to give\nclear and polite instructions.",
            font_size=24,
            color=BLACK,
            line_spacing=1.2
        )
        recap.shift(UP * 0.8)
        
        self.play(FadeOut(welcome, shift=UP * 0.5), run_time=0.5)
        self.play(Write(recap), run_time=2)
        self.wait(1.5)
        
        # Today's topic
        self.play(FadeOut(recap), run_time=0.6)
        
        topic_intro = Text(
            "Today's lesson is about something\nwe all experience every day — emotions.",
            font_size=26,
            color=SKUTOPIA_GREEN,
            line_spacing=1.2,
            weight=BOLD
        )
        topic_intro.shift(UP * 1.5)
        
        self.play(Write(topic_intro), run_time=2)
        self.wait(1.5)
        
        # Emoji transformation
        emoji_sequence = ["😊", "😢", "😠", "😍"]
        emoji = Text(emoji_sequence[0], font_size=80)
        emoji.shift(DOWN * 0.3)
        
        self.play(FadeIn(emoji, scale=1.2))
        for next_emoji in emoji_sequence[1:]:
            new_emoji = Text(next_emoji, font_size=80)
            new_emoji.move_to(emoji)
            self.play(Transform(emoji, new_emoji), run_time=0.8)
            self.wait(0.5)
        
        self.wait(1)
        
        # Main title
        self.play(
            FadeOut(topic_intro),
            FadeOut(emoji),
            run_time=0.6
        )
        
        lesson_num = Text("Lesson 3:", font_size=44, color=SKUTOPIA_YELLOW, weight=BOLD)
        title = Text(
            "Expressing Emotions",
            font_size=56,
            weight=BOLD,
            color=SKUTOPIA_GREEN
        )
        title_group = VGroup(lesson_num, title).arrange(DOWN, buff=0.3)
        title_group.shift(UP * 1)
        
        subtitle = Text(
            "Listening and Speaking – Grade 10 English",
            font_size=24,
            color=BLACK
        )
        subtitle.next_to(title_group, DOWN, buff=0.5)
        
        self.play(Write(lesson_num), Write(title), run_time=1.5)
        self.play(FadeIn(subtitle))
        self.wait(1)
        
        # Key message
        self.play(
            FadeOut(title_group, shift=UP * 0.5),
            FadeOut(subtitle, shift=UP * 0.5),
            run_time=0.6
        )
        
        message_bg = RoundedRectangle(
            width=12, height=3,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        message_bg.shift(DOWN * 0.2)
        
        message = Text(
            "We will learn how to express emotions —\nhow to show what we feel through our\nwords, tone, and expressions.",
            font_size=26,
            color=WHITE,
            line_spacing=1.3
        )
        message.move_to(message_bg)
        
        self.play(FadeIn(message_bg, scale=0.95), Write(message), run_time=2)
        self.wait(2)
        
        # Importance
        importance = Text(
            "Emotions help us connect with others.\nWhen we express them politely, we build\ngood relationships and understanding.",
            font_size=22,
            color=SKUTOPIA_YELLOW,
            line_spacing=1.2,
            weight=BOLD
        )
        importance.to_edge(DOWN, buff=1)
        
        self.play(FadeIn(importance, shift=UP * 0.3))
        self.wait(2)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8)


class AgreementDisagreement(Scene):
    """10.1.1.3 - Expressing intellectual attitudes"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        title = Text("Agreements & Disagreements", font_size=38, weight=BOLD, color=SKUTOPIA_GREEN)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title))
        
        subtitle = Text("Express your opinion respectfully", font_size=24, color=SKUTOPIA_YELLOW)
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(subtitle))
        self.wait(0.7)
        
        # Agreement section
        agree_box = RoundedRectangle(
            width=5.5, height=3.8,
            corner_radius=0.15,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.15,
            stroke_color=SKUTOPIA_GREEN,
            stroke_width=3
        )
        agree_box.shift(LEFT * 3 + UP * 0.2)
        
        agree_title = Text("✓ Agreement", font_size=28, weight=BOLD, color=SKUTOPIA_GREEN)
        agree_title.shift(LEFT * 3 + UP * 1.7)
        
        agree_phrases = VGroup(
            Text('"I concur with you."', font_size=20, color=BLACK),
            Text('"I totally agree."', font_size=20, color=BLACK),
            Text('"That\'s exactly right."', font_size=20, color=BLACK),
            Text('"I share your view."', font_size=20, color=BLACK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        agree_phrases.next_to(agree_title, DOWN, buff=0.5, aligned_edge=LEFT)
        
        self.play(Create(agree_box), Write(agree_title), run_time=1)
        for phrase in agree_phrases:
            self.play(FadeIn(phrase, shift=RIGHT * 0.2), run_time=0.5)
        
        self.wait(1)
        
        # Disagreement section
        disagree_box = RoundedRectangle(
            width=5.5, height=3.8,
            corner_radius=0.15,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.15,
            stroke_color=SKUTOPIA_YELLOW,
            stroke_width=3
        )
        disagree_box.shift(RIGHT * 3 + UP * 0.2)
        
        disagree_title = Text("✗ Disagreement", font_size=28, weight=BOLD, color=SKUTOPIA_YELLOW)
        disagree_title.shift(RIGHT * 3 + UP * 1.7)
        
        disagree_phrases = VGroup(
            Text('"I beg to differ."', font_size=20, color=BLACK),
            Text('"I don\'t agree."', font_size=20, color=BLACK),
            Text('"I see it differently."', font_size=20, color=BLACK),
            Text('"I respectfully disagree."', font_size=20, color=BLACK),

        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        disagree_phrases.next_to(disagree_title, DOWN, buff=0.5, aligned_edge=LEFT)
        
        self.play(Create(disagree_box), Write(disagree_title), run_time=1)
        for phrase in disagree_phrases:
            self.play(FadeIn(phrase, shift=RIGHT * 0.2), run_time=0.5)
        
        self.wait(1.5)
        
        # Important note
        note_bg = Rectangle(
            width=12, height=1.3,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.95,
            stroke_width=0
        )
        note_bg.to_edge(DOWN, buff=0.6)
        
        note_text = VGroup(
            Text("Remember:", font_size=24, weight=BOLD, color=SKUTOPIA_YELLOW),
            Text("Always be polite when you disagree!", font_size=22, color=WHITE)
        ).arrange(RIGHT, buff=0.3)
        note_text.move_to(note_bg)
        
        self.play(FadeIn(note_bg), Write(note_text), run_time=1.2)
        self.wait(2.5)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.7)


class GettingThingsDone(Scene):
    """10.1.1.4 - Getting clarification, advising, giving instructions"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        title = Text("Getting Things Done", font_size=40, weight=BOLD, color=SKUTOPIA_GREEN)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title))
        
        subtitle = Text("Making Requests & Giving Advice", font_size=26, color=SKUTOPIA_YELLOW)
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(subtitle))
        self.wait(0.7)
        
        # Three categories
        categories = [
            ("Getting Clarification", "❓",
             '"Could you clarify the point?"',
             '"Would you mind explaining that?"'),
            ("Advising & Warning", "⚠️",
             '"Would you please keep quiet?"',
             '"You should be careful."'),
            ("Giving Instructions", "📋",
             '"Could you please close the door?"',
             '"Would you kindly help me?"'),
        ]
        
        cards = []
        for i, (category, icon, ex1, ex2) in enumerate(categories):
            card_bg = RoundedRectangle(
                width=11, height=2.3,
                corner_radius=0.15,
                fill_color=SKUTOPIA_YELLOW if i % 2 == 0 else SKUTOPIA_GREEN,
                fill_opacity=0.2,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=3
            )
            
            icon_text = Text(icon, font_size=42)
            cat_text = Text(category, font_size=26, weight=BOLD, color=SKUTOPIA_GREEN)
            ex1_text = Text(ex1, font_size=20, color=BLACK, slant=ITALIC)
            ex2_text = Text(ex2, font_size=20, color=BLACK, slant=ITALIC)
            
            content = VGroup(
                cat_text,
                ex1_text,
                ex2_text
            ).arrange(DOWN, buff=0.3)
            
            content.move_to(card_bg)
            card = VGroup(card_bg, content)
            
            if i == 0:
                # First card - position at top
                card.shift(UP * 0.8)
                self.play(FadeIn(card, shift=UP * 0.2), run_time=1)
                cards.append(card)
                self.wait(1.2)
            elif i == 1:
                # Second card - position below first
                card.shift(DOWN * 1.8)
                self.play(FadeIn(card, shift=UP * 0.2), run_time=1)
                cards.append(card)
                self.wait(1.2)
            else:
                # Third card - slide in from bottom, move others up, fade out first
                card.shift(DOWN * 1.8)
                self.play(
                    FadeOut(cards[0], shift=UP * 0.5),
                    cards[1].animate.shift(UP * 2.6),
                    run_time=1
                )
                self.add(card)
                cards.append(card)
                self.wait(1.2)
        
        self.wait(2)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.7)


class SociallyAcceptableLanguage(Scene):
    """10.1.1.5 - Using appropriate language in different situations"""
    
    def construct(self):
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        title = Text("Socially Acceptable Language", font_size=36, weight=BOLD, color=SKUTOPIA_GREEN)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title))
        
        subtitle = Text("Use appropriate language for different people", font_size=24, color=SKUTOPIA_YELLOW)
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(subtitle))
        self.wait(0.7)
        
        # Greeting different people
        greet_title = Text("Greeting Different People:", font_size=28, weight=BOLD, color=SKUTOPIA_GREEN)
        greet_title.shift(UP * 1.3)
        self.play(Write(greet_title))
        self.wait(0.5)
        
        greetings = [
            ("To Young People", "👋", "Hello! / Hi!"),
            ("To Older People", "🙏", "Good morning/afternoon/evening"),
            ("To Teachers", "📚", "Good morning, Sir/Madam"),
        ]
        
        for i, (who, icon, greeting) in enumerate(greetings):
            card_bg = RoundedRectangle(
                width=10, height=1.2,
                corner_radius=0.12,
                fill_color=SKUTOPIA_YELLOW if i % 2 == 0 else SKUTOPIA_GREEN,
                fill_opacity=0.2,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            
            icon_text = Text(icon, font_size=32)
            who_text = Text(who, font_size=22, weight=BOLD, color=SKUTOPIA_GREEN)
            greet_text = Text(greeting, font_size=20, color=BLACK)
            
            # Position who_text at fixed left position
            who_text.move_to(card_bg.get_left() + RIGHT * 2.5)
            # Position greet_text to the right of who_text
            greet_text.next_to(who_text, RIGHT, buff=0.8)
            
            content = VGroup(who_text, greet_text)
            
            card = VGroup(card_bg, content)
            card.shift(UP * (0.3 - i * 1.3))
            
            self.play(FadeIn(card, shift=DOWN * 0.15), run_time=0.7)
            self.wait(0.6)
        
        self.wait(1)
        self.play(*[FadeOut(mob) for mob in [greet_title] + list(self.mobjects[2:])], run_time=0.5)
        
        # Other situations
        other_title = Text("Other Situations:", font_size=28, weight=BOLD, color=SKUTOPIA_GREEN)
        other_title.shift(UP * 1.8)
        self.play(Write(other_title))
        self.wait(0.5)
        
        situations = [
            ("Inviting", '"I have the pleasure of inviting you to..."'),
            ("Offering", '"Would you accept my...?"'),
            ("Starting Conversation", '"Did you know that...?"'),
        ]
        
        for i, (situation, example) in enumerate(situations):
            card_bg = RoundedRectangle(
                width=10.5, height=1.1,
                corner_radius=0.12,
                fill_color=SKUTOPIA_GREEN,
                fill_opacity=0.15,
                stroke_color=SKUTOPIA_GREEN,
                stroke_width=2
            )
            
            sit_text = Text(situation, font_size=24, weight=BOLD, color=SKUTOPIA_GREEN)
            ex_text = Text(example, font_size=20, color=BLACK, slant=ITALIC)
            
            content = VGroup(sit_text, ex_text).arrange(DOWN, buff=0.2)
            content.move_to(card_bg)
            
            card = VGroup(card_bg, content)
            card.shift(UP * (0.5 - i * 1.2))
            
            self.play(FadeIn(card, shift=DOWN * 0.15), run_time=0.7)
            self.wait(0.7)
        
        self.wait(2)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != logo], run_time=0.7)


class Conclusion(Scene):
    """Scene 5: Review and Conclusion (1 min)"""
    
    def construct(self):
        # Logo
        logo = Text("Skutopia Academy", font_size=20, weight=BOLD, color=SKUTOPIA_GREEN)
        logo.to_corner(UL, buff=0.3)
        self.add(logo)
        
        # Title
        title = Text(
            "Let's Review!",
            font_size=52,
            weight=BOLD,
            color=SKUTOPIA_GREEN
        )
        title.shift(UP * 3.2)
        
        self.play(Write(title, run_time=1.2))
        self.wait(0.8)
        
        # Review box - What we learned today
        review_bg = RoundedRectangle(
            width=12, height=4.2,
            corner_radius=0.3,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.95,
            stroke_width=0
        )
        review_bg.shift(UP * 0.6)
        
        review_title = Text(
            "What We Learned Today:",
            font_size=32,
            weight=BOLD,
            color=SKUTOPIA_YELLOW
        )
        
        review_points = VGroup(
            Text("✔ Giving directions means telling someone how to go", font_size=22, color=WHITE),
            Text("   from one place to another.", font_size=22, color=WHITE),
            Text("✔ Use clear steps and landmarks to guide them.", font_size=22, color=WHITE),
            Text("✔ Use polite words to make your speech respectful.", font_size=22, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        
        review_content = VGroup(review_title, review_points).arrange(DOWN, buff=0.6)
        review_content.move_to(review_bg)
        
        self.play(FadeIn(review_bg, scale=0.95))
        self.play(Write(review_title), run_time=1)
        self.wait(0.5)
        
        for point in review_points:
            self.play(FadeIn(point, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(0.3)
        
        self.wait(1.5)
        
        # Key message
        key_msg_bg = RoundedRectangle(
            width=11, height=1.3,
            corner_radius=0.15,
            fill_color=SKUTOPIA_YELLOW,
            fill_opacity=0.9,
            stroke_width=0
        )
        key_msg_bg.next_to(review_bg, DOWN, buff=0.3)
        
        key_msg = Text(
            "Remember: Good communication is clear, kind, and helpful.",
            font_size=24,
            color=SKUTOPIA_GREEN,
            weight=BOLD
        )
        key_msg.move_to(key_msg_bg)
        
        self.play(FadeIn(key_msg_bg), Write(key_msg), run_time=1.5)
        self.wait(2)
        
        # Fade out review content
        self.play(
            FadeOut(review_bg),
            FadeOut(review_content),
            FadeOut(key_msg_bg),
            FadeOut(key_msg),
            run_time=0.8
        )
        
        # Next lesson teaser
        next_title = Text(
            "Coming Next:",
            font_size=36,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        next_title.shift(UP * 2.0)
        
        next_lesson_bg = RoundedRectangle(
            width=11, height=2.5,
            corner_radius=0.2,
            fill_color=SKUTOPIA_GREEN,
            fill_opacity=0.9,
            stroke_width=0
        )
        next_lesson_bg.shift(DOWN * 0.5)
        
        next_lesson_title = Text(
            "Lesson 2: Giving Instructions",
            font_size=32,
            color=SKUTOPIA_YELLOW,
            weight=BOLD
        )
        
        next_lesson_desc = Text(
            "Learn how to explain how to do something\nstep-by-step.",
            font_size=24,
            color=WHITE,
            line_spacing=1.2
        )
        
        next_content = VGroup(next_lesson_title, next_lesson_desc).arrange(DOWN, buff=0.4)
        next_content.move_to(next_lesson_bg)
        
        self.play(Write(next_title), run_time=1)
        self.play(FadeIn(next_lesson_bg, scale=0.95))
        self.play(Write(next_content), run_time=1.5)
        self.wait(2)
        
        # Final message
        final_msg = Text(
            "See you there, and keep practicing your English every day!",
            font_size=26,
            color=SKUTOPIA_YELLOW,
            slant=ITALIC,
            weight=BOLD
        )
        final_msg.to_edge(DOWN, buff=0.6)
        
        self.play(FadeIn(final_msg, shift=UP * 0.3))
        self.wait(2.5)
        
        # Fade all
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.2)
