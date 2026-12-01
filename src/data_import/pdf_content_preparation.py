
from import_pdfs import read_new_pdfs


for string in read_new_pdfs():
   for line in string.splitlines():
       #TODO patternmatch um den beginn der Einkäufe zufinden und das Datum zu extrahieren, dann die Einkäufe mit Datum, Preis, (Gewicht wenn enthalten) und Supermarkt abspeichern
       
       print(line)
