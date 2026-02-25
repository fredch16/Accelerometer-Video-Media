from manim import *

class VelocityBreakdown(Scene):
	def construct(self):
		# 1. Acceleration Intro
		accel_text = Text("Acceleration:", font_size=32).to_edge(UP)
		accel_def = Text("The rate at which your velocity changes.", font_size=40, color=YELLOW)
		accel_eq = MathTex(r"a = \frac{\Delta v}{\Delta t}", font_size=72).next_to(accel_def, DOWN, buff=0.5)

		self.play(AddTextLetterByLetter(accel_text), run_time = 1.0)
		self.play(AddTextLetterByLetter(accel_def), run_time = 1)
		self.wait(3)
		self.play(Write(accel_eq))
		self.wait(2)

		# "Now that sounds complicated — but let’s break it down."
		# REMOVE EQUATION and Intro text
		self.play(FadeOut(accel_text), FadeOut(accel_def), FadeOut(accel_eq))
		self.wait(0.5)

		# 2. Velocity First
		v_header = Text("Velocity First", color=BLUE).to_edge(UP)
		v_desc = BulletedList(
			"How fast something is moving",
			"And in which direction",
			buff=0.5
		).scale(0.8).shift(UP*0.5)

		self.play(AddTextLetterByLetter(v_header), run_time = 0.5)
		# Instead of self.play(Write(v_desc))
		# Use this for a clean, non-glowing "drift" entrance:

		self.play(Write(v_desc), run_time = 2)

		# For the "meters per second" text:
		unit_text = Text("meters per second", font_size=36, color=GRAY).shift(DOWN*1.5)
		self.play(AddTextLetterByLetter(unit_text), run_time = 1)
		self.wait(2)

		# 3. Units Animation: "meters per second" -> m/s
		# unit_text = Text("meters per second", font_size=36, color=GRAY).shift(DOWN*1.5)
		unit_math = MathTex(r"m/s", font_size=48).move_to(unit_text.get_center())

		self.wait(1)
		# Professional transformation
		self.play(ReplacementTransform(unit_text, unit_math))
		self.wait(1)

		# 4. The Car Example
		# Clear the list to make room for the math
		self.play(FadeOut(v_desc, unit_math), run_time = 0.5)
		# self.play(FadeOut(unit_math), run_time = 0.5)
		
		car_context = Text("If a car travels 100m in 5s...", font_size=32, color=BLUE_B).shift(UP*0.5)
		# Animated equation building
		calc = MathTex(
			r"v = \frac{100m}{5s}", 
			r" = 20", 
			r"m/s",
			font_size=60
		).next_to(car_context, DOWN, buff=0.5)

		self.play(AddTextLetterByLetter(car_context), run_time = 1.0)
		self.wait(2)
		self.play(Write(calc[0])) # Show 100m/5s
		self.wait(1)
		self.play(Write(calc[1])) # Show = 20
		self.play(Write(calc[2])) # Show m/s
		
		# Highlight the final result
		box = SurroundingRectangle(calc, color=YELLOW, buff=0.2)
		self.play(Create(box))
		self.wait(3)

		# --- NEW SECTION: ACCELERATION REVISITED ---
		# Clear the previous car example
		self.play(FadeOut(car_context, calc, box, v_header))

		accel_def_new = Text("The rate at which your velocity changes.", font_size=40, color=YELLOW).next_to(accel_text, DOWN, buff = 1)
		# 1. Immediate Show (No animation to show we've seen this)
		self.add(accel_text, accel_def_new) # .add is instant, no animation
		self.wait(1)

		# 2. Logic: Change in velocity over time
		# We build this formula to explain the units
		logic_formula = MathTex(
			r"a = \frac{\text{change in velocity} }{\text{time} }", 
			font_size=42
		).next_to(accel_def_new, DOWN, buff=1)
		
		self.play(FadeIn(logic_formula, shift=UP))
		self.wait(2)

		# 3. The Unit Merge (The most important visual)
		# Start with the written words
		unit_words = Text("meters per second per second", font_size=36, color=GRAY).shift(DOWN*2.5)
		self.play(AddTextLetterByLetter(unit_words), run_time=1.5)
		self.wait(1)

		# Step A: Transform words to fraction form (m/s / s)
		unit_step_1 = MathTex(r"\frac{m/s}{s}", font_size=60).move_to(unit_words.get_center())
		self.play(ReplacementTransform(unit_words, unit_step_1))
		self.wait(1)

		# Step B: Merge into m/s^2
		unit_step_2 = MathTex(r"m/s^2", font_size=72, color=YELLOW).move_to(unit_step_1.get_center())
		
		# We use a 'flash' to emphasize the squared part
		self.play(
			ReplacementTransform(unit_step_1, unit_step_2),
			Flash(unit_step_2, color=YELLOW, flash_radius=0.5)
		)
		self.wait(3)