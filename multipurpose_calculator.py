import math
class Calculate_Basic:
  def add():
    while True:
      try:
        addends_amount = int(input("How many addends do you need: "))
      except ValueError:
        print("Could you please try again.")
        continue
      if addends_amount <= 0:
        print("That input is invalid, could you try again.")
        continue
      sum_value = 0
      for i in range(1, addends_amount + 1):
        while True:
          addend = input(f"Input addend {i}: ").lower().strip()
          if addend.startswith("quit"):
            print("Alright, let us break this thing.")
            return None
          try:
            processed_addend = float(addend)
          except ValueError:
            print(f"Could you please try again. Your input for addend {i} is invalid")
            continue
          sum_value += processed_addend
          break
        if i == addends_amount:
          return(f"Here is your sum: {sum_value}")


  def subtract():
    while True:
      Minuend_input = input("Input the Minuend or first value of your problem: ").lower().strip()
      if Minuend_input.startswith("quit"):
        print ("You have chosen to recall")
        return None
      try:
        Processed_Minuend = float(Minuend_input)
      except ValueError:
        print("Could you try again.")
        continue
      Minuend = Processed_Minuend
      while True:
        Subtrahend_input = input("Now input the subtrahend or second value of your problem: ").lower().strip()
        if Subtrahend_input.startswith("quit"):
          print("You have chosen to quit at this point.")
          return None
        try:
          Processed_Subtrahend = float(Subtrahend_input)
        except ValueError:
          print("Could you try again")
          continue
        Subtrahend = Processed_Subtrahend
        break
      difference_value = Minuend - Subtrahend
      return(f"Here is your difference: {difference_value}")

  def multiply():
    while True:
      Factors_input = input("How many factors do you need to find the product: ").lower().strip()
      if Factors_input.startswith("quit"):
        print("You have chosen to recall")
        return None
      try:
        Factors_Amount = int(Factors_input)
      except ValueError:
        print("Could you try again")
        continue
      if Factors_Amount <= 0:
        print("Invalid input, could you try again")
        continue
      product = 1

      for factor in range(1, Factors_Amount + 1):
        while True:
          Factor = input(f"Input Factor no.{factor}: ")
          if Factor.startswith("quit"):
            print("You have chosen to recall.")
            print("Going back")
            return None
          try:
            Processed_Factor = float(Factor)
          except ValueError:
            print("Could you try again, your input was invalid.")
            continue
          product *= Processed_Factor
          break
        if factor == Factors_Amount:
          return(f"Here is your product: {product}")



  def divide():
    while True:
      Dividend_input = input("Input the Dividend or the value you wish to divide: ").lower().strip()
      if Dividend_input.startswith("quit"):
        return "You have chosen to recall"
      try:
        Processed_Dividend = float(Dividend_input)
      except ValueError:
        print("Invalid input, could you try again.")
        continue
      Dividend = Processed_Dividend
      while True:
        Divisor_input = input("Now input the Divisor or the value you would divide the dividend with: ").lower().strip()
        if Divisor_input.startswith("quit"):
          print("You have chosen to recall.")
          print("Going back")
          return None
        try:
          Processed_Divisor = float(Divisor_input)
        except ValueError:
          print("Invalid Input, could you try again.")
          continue
        if Processed_Divisor == 0:
          print("Undefined, could you try again.")
          continue
        Divisor = Processed_Divisor
        break
      Quotient = Dividend/Divisor
      return (f"Here is your Quotient: {Quotient}")

  def powers():
    while True:
      base_input = input("The number being powered or base: ").lower().strip()
      if base_input.startswith("quit"):
        print("You have chosen to recall")
        return None
      try:
        processed_base = float(base_input)
      except ValueError:
        print("Invalid input, could you try again.")
        continue
      base = processed_base
      while True:
        exponent_input = input("Input the power of the base, only integer form: ").lower().strip()
        if exponent_input.startswith("quit"):
          print("You have chosen to recall at this point")
          return None
        try:
          processed_exponent = int(exponent_input)
        except valueError:
          print("Invalid input, could you try again.")
          continue
        if processed_exponent < 0:
          print("Invalid input because of negative power.")
        exponent = processed_exponent
        break
      product = None
      if exponent == 0:
        product = 1
      else:
        product = base**exponent
      return(f"Here is the product: {product}")
      
  def roots():
    while True:
      radical_input = input("Input the power of the root, in integer form: ").lower().strip()
      if radical_input.startswith("quit"):
        print("You have chosen to recall")
        return None
      try:
        processed_radical = int(radical_input)
      except ValueError:
        print("Invalid input, could you try again.")
        continue
      if processed_radical < 0:
        print("Invalid input, radicand is negative")
        continue
      radical = processed_radical
      while True:
        Radicand_input = input("Input the radicand or the value inside the radical: ").lower().strip()
        if Radicand_input.startswith("quit"):
          print("You have chosen to recall at this point")
          return None
        try:
          processed_radicand = float(Radicand_input)
        except ValueError:
          print("Invalid input, could you try again.")
          continue
        radicand = processed_radicand
        break
      root = None
      if radicand < 0 and radical % 2 == 0 and radical <= 0:
        return ("Null")
      elif radicand < 0 and radical % 2 != 0:
        root = radicand**(1/radical)
      return(f"Here is the root of √{radical}: {root}")
  def factorial():
    while True:
      factorial_input = input("Input the value of the factorial: ").lower().strip()
      if factorial_input.startswith("quit"):
        print("You have chosen to recall at this point")
        return None
      try:
        processed_factorial = int(factorial_input)
      except ValueError:
        print("Invalid input, could you try again.")
        continue
      factorial = processed_factorial
      initial_value = factorial
      factor = factorial - 1
      for factor in range(factorial):
        if factor >= 1:
          initial_value *= factor
          factor -= 1
        else:
          return (f"Here is the value of the factorial: {initial_value}")

class 2Dimensional:
  def Calculate_Area():
    pass
  def Calculate_Sidelengths():
    pass
  def Calculate_Circumference():
    pass
  def Calculate_Altitude():
    pass

class Circle(2Dimensional):
  pass
class Quadrilateral(2Dimensional):
  pass
class Triangle(2Dimensional):
  pass

class 3Dimnsional:
  def Calculate_Volume():
    pass
  def Calculate_Sidelength():
    pass
  def Calculate_Surfacearea():
    pass
  def Calculate_Altitude():
    pass

class Sphere(3Dimnsional):
  pass
class Prism(3Dimnsional):
  pass
class Triangle(3Dimnsional):
  pass
