import time, sys

try:
    import bext
except ImportError:
    print('Ten program wymaga modułu bext. Zainstaluj go wpisując: pip install bext')
    sys.exit()

print('Tęcza, autor: Al Sweigart.')
print('Naciśnij Ctrl+C, by zatrzymać program.')
time.sleep(2)

indent = 0
indentIncreasing = True
# Lista kolorów, aby skrócić kod:
COLORS = ['red', 'yellow', 'green', 'blue', 'cyan', 'purple', 'white']

try:
    while True:
        # 1. Wypisz wcięcie
        print(' ' * indent, end='')

        # 2. Wypisz segmenty tęczy
        for color in COLORS:
            bext.fg(color)
            print('##', end='')
        
        # 3. KLUCZOWE: Przejdź do nowej linii!
        print()

        # 4. Logika odbijania (taka jak u Ciebie)
        if indentIncreasing:
            indent += 1
            if indent == 60:
                indentIncreasing = False
        else:
            indent -= 1
            if indent == 0:
                indentIncreasing = True

        time.sleep(0.02)
        
except KeyboardInterrupt:
    bext.fg('reset') # Przywróć domyślny kolor konsoli
    sys.exit()