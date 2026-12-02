base_price = 15
age = 21
seat_type = 'Gold'
show_time = 'Evening'

if age > 17:
    print('User is eligible to book a ticket.')

if age >= 21:
    print('User is eligible for Evening show.')
else:
    print('User is not eligible for Evening show.')

is_member = True
is_weekend = False

discount = 0

if is_member and age >= 21:
    discount += 3
    print('User qualifies for a member discount')
else:
    print('User does not qualify for a member discount')

print(f'Discount: {discount:.2f}')

extra_charge = 0
if show_time == 'Evening' or is_weekend:
    extra_charge = 2
    print('Extra charge will be applied. ')
else:
    print('No extra charge will be applied.')

print(f'Extra charge: {extra_charge:.2f}')

if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
    print('Ticket booking condition is satisfied.')
    service_charges = 0
    if seat_type == 'Premium':
        service_charges = 5
    elif seat_type == 'Gold':
        service_charges = 3
    else:
        service_charges = 1  
        print(f'Service charges: {service_charges: .2f}') 
    final_price = base_price + extra_charge + service_charges - discount
    print(f'Final ticket price: {final_price:.2f}') 
else:

    print('Ticket booking condition is not satisfied.')