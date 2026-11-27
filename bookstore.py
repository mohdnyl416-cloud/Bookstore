
def calculate_bill(quantity, price_per_book):

    if quantity <= 0 or price_per_book <= 0:
        raise ValueError("Quantity and price must be positive")

    total_amount = quantity * price_per_book

    # Calculate discount based on quantity
    if quantity <= 5:
        discount_rate = 0
    elif quantity <= 10:
        discount_rate = 5
    elif quantity <= 20:
        discount_rate = 10
    else:
        discount_rate = 15

    discount = total_amount * discount_rate / 100

    final_amount = total_amount - discount

    return {
        "quantity": quantity,
        "price_per_book": price_per_book,
        "total_amount": total_amount,
        "discount_rate": discount_rate,
        "discount": discount,
        "final_amount": final_amount
    }


if __name__ == "__main__":

    print("================================")
    print("       BOOKSTORE BILL")
    print("================================")

    quantity = int(input("Enter number of books: "))
    price = float(input("Enter price per book: Rs. "))

    try:
        bill = calculate_bill(quantity, price)

        print("\n========== PURCHASE DETAILS ==========")
        print("Number of Books  :", bill["quantity"])
        print("Price per Book   : Rs.", bill["price_per_book"])
        print("Total Amount     : Rs.", bill["total_amount"])
        print("Discount         :", bill["discount_rate"], "%")
        print("Discount Amount  : Rs.", bill["discount"])
        print("Final Payable    : Rs.", bill["final_amount"])
        print("======================================")

    except ValueError as error:
        print("Error:", error)
