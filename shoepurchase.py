#!/bin/python3
from Shoes import Shoes
low = Shoes ('And ls', 30)
medium = Shoes ('Air Force ls', 120)
high = Shoes ('Off Whites', 400)
try:
  shoe budget = float(input('What is your shoe budget?'))
  except ValueError:
    exit('Please enter a number')
    for shoes in [high, medium, low]:
      shoes.buy (shoe_budget)
