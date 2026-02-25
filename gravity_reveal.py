from manim import *

class GravityReveal(Scene):
	def construct(self):
		# 1. The Hook
		hook_text = Text("The Mind-Bending Part", color=PURPLE).to_edge(UP)
		self.play(Write(hook_text))
		
		statement = Text("Accelerometers don't measure velocity.", font_size=32).shift(UP*1.5)
		statement_2 = Text("They measure acceleration directly.", font_size=32, color=YELLOW).next_to(statement, DOWN)
		
		self.play(FadeIn(statement, shift=UP))
		self.wait(1)
		self.play(Write(statement_2))
		self.wait(2)
		
		# 2. The Gravity Reveal
		self.play(FadeOut(statement), FadeOut(statement_2))
		
		crazy_text = Text("And even crazier...", font_size=40, slant=ITALIC).shift(UP*2)
		gravity_def = Text("They measure gravity.", font_size=48, color=RED)
		
		self.play(Write(crazy_text))
		self.play(GrowFromCenter(gravity_def))
		self.play(Indicate(gravity_def)) # Makes the text 'pop'
		self.wait(1)

		# 3. The Visual Metaphor: The Desk Scenario
		# Create a 'Desk' line and a 'Chip' square
		desk = Line(LEFT*3, RIGHT*3, color=GRAY).shift(DOWN*2)
		chip = Square(side_length=0.8, fill_opacity=1, color=BLUE_B).next_to(desk, UP, buff=0)
		chip_label = Text("MPU6050", font_size=20).move_to(chip.get_center())
		
		self.play(Create(desk), FadeIn(chip), FadeIn(chip_label))
		
		# 4. The "Readout" - This is the clever part
		# Create a digital gauge showing 9.81
		readout_box = RoundedRectangle(corner_radius=0.1, height=1, width=2.5, color=WHITE).to_edge(RIGHT, buff=1)
		readout_title = Text("SENSOR READ", font_size=16, color=GRAY).next_to(readout_box, UP, buff=0.1)
		
		# We start at 0 and 'climb' to 9.81
		readout_val = DecimalNumber(0, num_decimal_places=2, color=RED_A).move_to(readout_box.get_center())
		unit_label = Text("m/s²", font_size=20).next_to(readout_val, RIGHT, buff=0.1)
		
		self.play(Create(readout_box), Write(readout_title), FadeIn(readout_val), FadeIn(unit_label))
		self.wait(1)

		# Gravity Vector Animation
		gravity_arrow = Arrow(start=chip.get_top(), end=chip.get_top() + DOWN*2.5, color=RED, buff=0)
		gravity_label = MathTex(r"9.81", font_size=36, color=RED).next_to(gravity_arrow, LEFT)

		self.play(
			Create(gravity_arrow),
			Write(gravity_label),
			# Animate the digital readout climbing to 9.81
			ChangeDecimalToValue(readout_val, 9.81),
			run_time=2
		)
		
		not_zero = Text("It's not zero.", font_size=36, color=YELLOW).next_to(readout_box, DOWN, buff=0.5)
		self.play(AddTextLetterByLetter(not_zero))
		self.play(Circumscribe(readout_box, color=YELLOW))
		self.wait(3)