import random

def main():
  print("--- Welcome to Number Guessing Game ---")
  print("\n--- Levels ---")
  print("1. Easy")    # 1 to 10  || max attempts = 5
  print("2. Medium")  # 1 to 50  || max attempts = 7
  print("3. Hard")    # 1 to 100 || max attempts = 10

  try:
    choice = int(input("\nChoose the difficulty level: "))

    if(choice == 1):
      max_num = 10
      max_attempts = 5

    elif(choice == 2):
      max_num = 50
      max_attempts = 7

    elif(choice == 3):
      max_num = 100
      max_attempts = 10
   
    else:
      print("Invalid choice! Please choose a valid option(1-3).")
      return

  except ValueError:
    print("--- Invalid input! ---")
    return

  rand_num = random.randint(1, max_num)   # max is inclusive
  attempts = 0

  while True:
    try:
      guess = int(input(f"\nGuess the number between 1 and {max_num}: "))
      attempts += 1

      if guess == rand_num:
            print(f"\nCorrect! The number was {rand_num}.")
            print(f"It took you {attempts} attempts.")
            break

      if guess < rand_num:
          print("Try higher!")
      else:
          print("Try lower!")

      if attempts >= max_attempts:
          print(f"\nFailed! You have no attempts left. The number was {rand_num}.")
          break

    except ValueError:
      print("--- Invalid input! ---")
  

if __name__ == "__main__":
  main()

