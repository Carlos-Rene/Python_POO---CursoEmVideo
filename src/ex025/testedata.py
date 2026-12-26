from datetime import date

data = date.fromisoformat('2005-12-27')
if (data.day, data.month) > (date.today().day, date.today().month):
    # pra completar +1 ano, o mes e o dia tem que ser > mes e o dia atual 
    # nao subtrai
    print(0)
else:
    # -1
    print(1)