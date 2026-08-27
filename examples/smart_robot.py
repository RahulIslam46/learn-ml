import time

temperature = 80
real_answer = 10

# The robot starts knowing nothing (multiplier is 0)
multiplier = 0.0  

print("🤖 Robot is starting to learn BY ITSELF!\n")

for step in range(6):
    guess = temperature * multiplier
    mistake = real_answer - guess
    
    print(f"Step {step+1}: Robot guesses {guess:.1f} cups.")
    
    if mistake == 0:
        print("   Perfect!\n")
    else:
        print(f"   Oops, missed by {mistake:.1f} cups. Adjusting the multiplier...")
        
        # This is where the robot Learns! It tweaks its own multiplier.
        multiplier = multiplier + 0.025
        time.sleep(2) # Pause for 2 seconds so you can read it

print(f"🎉 The Robot figured it out! The perfect multiplier is {multiplier:.3f}")
