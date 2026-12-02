available_egg = 1
available_flour = 2
available_sugar = 3

def check_kitchen_stock():
    total_items = available_egg + available_flour + available_sugar
    print(f'The Kitchen has {total_items} total items:')
    print(f'- {available_egg} egg')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

check_kitchen_stock()

def use_egg(available_egg, egg_to_use):
    if egg_to_use > available_egg:
        print('Not enough eggs available.')
        return(available_egg)
    print(f'{egg_to_use} egg(s) used out of {available_egg} available.')
    return(available_egg - egg_to_use)

use_egg(available_egg, 1)

def make_fried_egg(available_egg):
    has_enough_egg = available_egg >= 1
    if has_enough_egg:
        available_egg = use_egg(available_egg, 1)
        print('Fried egg made.')
    else:
        print('Not enough eggs to make a fried egg.')
    return(available_egg)

available_egg = make_fried_egg(available_egg)

check_kitchen_stock()

