"""Landmark refinements are activated here, without changing the west scene."""
from kit import refinements
def register():
 import canteens,basichall,scholars,eastgate,southgate
 refinements.update(A01=southgate.gate,A02=scholars.lecture_front,C01=scholars.library_front,D01=eastgate.spring_front,D02=eastgate.kaiyuan_front,B02=basichall.tower,E15=canteens.first,E16=canteens.second,E17=canteens.third)
