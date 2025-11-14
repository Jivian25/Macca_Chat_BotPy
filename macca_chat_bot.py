import tkinter as tk

menu = ["fries", "cheese burger", "beef burger", "big mac"]# Menu items
Prices = [3.00, 5.00, 6.00, 7.00]# Prices of menu items
Prices_sizes = [0.50, 1, 1.50]# Prices for sizes of fries
shopping_cart = []# Shopping cart
# Functions

def animate_typing_text(label, full_text: str, delay_ms: int, seen=False, delay_in_ms=0, char_index=0):
    """
    Animates text in a Tkinter Label by revealing it character by character.

    Args:
        label (tk.Label): The Tkinter Label widget to animate.
        full_text (str): The complete text to be displayed.
        delay_ms (int): The delay in milliseconds between each character reveal.
        seen (bool): Whether the full text has been shown once.
        delay_in_ms (int): Delay before clearing or resetting text.
        char_index (int): Current index of the character to reveal.
    """
    if char_index < len(full_text) and full_text != "a":
        current_text = full_text[:char_index + 1]

        if seen and delay_in_ms != 0:
            print("waiting", label, full_text, delay_ms, seen, delay_in_ms, char_index)
            seen = False
            # Pass the function, not call it
            label.after(delay_in_ms, animate_typing_text, label, full_text, delay_ms, seen, delay_in_ms, char_index)

        else:
            label.config(text=current_text)
            label.after(delay_ms, animate_typing_text, label, full_text, delay_ms, seen, delay_in_ms, char_index + 1)

        print("animating", label, full_text, delay_ms, seen, delay_in_ms, char_index)
    else:
        label.config(text=full_text)


def submit_item(event=None):
    item = entry.get().lower()#get what the user submits and decaplitises it
    entry.delete(0, tk.END)
    
    if "fries" in item:
        size_window = tk.Toplevel(window)
        size_window.geometry("320x150")
        size_window.config(bg="black")
        size_window.title("Choose Size")
        tk.Label(size_window,font=('Comic Sans MS', 15), text="What size fries would you like?", fg="green", bg="black").pack()
        
        def choose_size(size):
            shopping_cart.append(f"fries ({size})")
            size_window.destroy()
            update_cart()
        
        tk.Button(size_window, text="Small", command=lambda: choose_size("small"), width=10, height=5).pack(side=tk.LEFT, padx=(10, 15))
        tk.Button(size_window, text="Medium", command=lambda: choose_size("medium"), width=10, height=5).pack(side=tk.LEFT, padx=15)
        tk.Button(size_window, text="Large", command=lambda: choose_size("large"), width=10, height=5).pack(side=tk.LEFT, padx=15)

    elif "cheese" in item:
        shopping_cart.append("Cheese Burger")
        update_cart()
    elif "beef" in item:
        shopping_cart.append("Beef Burger")
        update_cart()
    elif "big mac" in item:
        shopping_cart.append("Big Mac")
        update_cart()
    elif "a" in item:
        shopping_cart.append("A")
        update_cart()
    else:
        output_label.config(text="Sorry, that's not on the menu!")

def delete_text():
    entry.delete(0, tk.END)

def backspace_text():
    entry.delete(len(entry.get()) - 1, tk.END)

def update_cart():
    animate_typing_text(output_label, f"Cart: {', '.join(shopping_cart)}", 50)

def check_out():

    def close_window():
            check_out_window.destroy()

    def clear_cart():
            cart_lable.config(text="Your cart is now empty.")
            shopping_cart.clear()
            update_cart()

    def pay_now():
            if shopping_cart.__len__() > 0:
                animate_typing_text(cart_lable, "you dont got no money lol", 10)
                update_cart()
            else:
                animate_typing_text(cart_lable, "Your cart is already empty. buy somthing broke boi", 10)
    
    if shopping_cart.__len__() > 0:
        check_out_window = tk.Toplevel(window)
        check_out_window.geometry("800x380")
        check_out_window.config(bg="black")
        check_out_window.title("The check out window")

        amount_of_repeats = 1
        menu_copy = menu.copy()
        shopping_cart_copy = shopping_cart.copy()

        for item in Prices:
            item_str = str(item)
            menu_copy.insert(amount_of_repeats, item_str)
            #shopping_cart_copy.insert(amount_of_repeats, item_str)
            amount_of_repeats += 2

        cart_lable = tk.Label(check_out_window, text="", font=('Comic Sans MS', 25), fg='green', bg='black')
        cart_lable.pack(anchor='n', pady=10, padx=10)
        animate_typing_text(cart_lable, f"Your Cart Contains: {', '.join(shopping_cart)}", 100)

        item_price_label = tk.Label(check_out_window, text=f"Item Prices: {', '.join(shopping_cart_copy)}", 
                                    font=('Comic Sans MS', 20), fg='green', bg='black', wraplength=800, justify="center")
        item_price_label.pack(anchor="n",pady=10)

        total_price = 0.0

        for item in shopping_cart:
            if "fries" in item:
                if "small" in item:
                    total_price += Prices[0] + Prices_sizes[0]
                elif "medium" in item:
                    total_price += Prices[0] + Prices_sizes[1]
                elif "large" in item:
                    total_price += Prices[0] + Prices_sizes[2]

            elif item == "cheese burger":
                total_price += Prices[1]
            elif item == "beef burger":
                total_price += Prices[2]
            elif item == "big mac":
                total_price += Prices[3]
            elif item == "a":
                total_price += 10.00  # Assuming 'a' is a special item priced at $10.00

        total_price_label = tk.Label(check_out_window, text=f"Total Price: ${total_price:.2f}", 
                        font=('Comic Sans MS', 20), fg='green', bg='black')
        total_price_label.pack(anchor='n', pady=10, padx=10)


        item_cost_label = tk.Label(check_out_window, text=f"Itemized Costs:{menu_copy}", font=('Comic Sans MS', 20), fg='green', bg='black', wraplength=800, justify="center")
        item_cost_label.pack(pady=10)
        menu_copy.clear()

        tk.Button(check_out_window, text="Close Window", command=close_window, font=('Comic Sans MS', 20), width=15).pack(side=tk.LEFT, padx=15)
        tk.Button(check_out_window, text="Clear Cart", command=clear_cart, font=('Comic Sans MS', 20), width=15).pack(side=tk.LEFT, padx=15)
        tk.Button(check_out_window, text="pay now", command=pay_now, font=('Comic Sans MS', 20), width=15).pack(side=tk.LEFT, padx=15)

    else:
        output_label.config(text="Sorry, you have nothing in your cart please order somthing")

def remove_item_from_cart():
    if shopping_cart.__len__() > 0:
        item_in_cart_remove_window = tk.Toplevel(window)#creats new window
        item_in_cart_remove_window.geometry("920x350")
        item_in_cart_remove_window.config(bg='black')
        item_in_cart_remove_window.title("revome an item from your cart")

        #exspo label exsplans what they have to do for the delete to work
        exspo_lable = tk.Label(item_in_cart_remove_window, text="please type the item you eant to remove exactly how it is typed",
                                  font=('Comic Sans MS', 20), fg='green', bg='black')
        exspo_lable.pack()
        #for them 
        entry_of_removing_item = tk.Entry(item_in_cart_remove_window, font=('Comic Sans MS', 30), bg='black', fg='#25d000', width=20)
        entry_of_removing_item.pack(pady=20)
        
        def delete_item(event=None):
            item_deleted = entry_of_removing_item.get().lower()#get what the user submits and decaplitises it
            entry_of_removing_item.delete(0, tk.END)
                
            if item_deleted in shopping_cart:
                shopping_cart.remove(item_deleted)
                animate_typing_text(exspo_lable, f"The item, {item_deleted} was removed", 50)
                update_cart()
                cart_lable_1.config(text=f"Cart: {', '.join(shopping_cart)}")
            else:
                exspo_lable.config(text="thats not in your cart try agen")

        def close_window():
            item_in_cart_remove_window.destroy()

        button_frame_remove = tk.Frame(item_in_cart_remove_window, bg="black")
        button_frame_remove.pack()
        
        tk.Button(button_frame_remove, text="delete", command=delete_item, font=('Comic Sans MS', 20), width=15).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame_remove, text="close window", command=close_window, font=('Comic Sans MS', 20), width=15).pack(side=tk.LEFT, padx=10)

        cart_lable_1 = tk.Label(item_in_cart_remove_window, text=f"cart: {', '.join(shopping_cart)}",font=('Comic Sans MS', 20), fg='green', bg='black')
        cart_lable_1.pack()

        entry_of_removing_item.bind("<Return>", delete_item)


    else:
        output_label.config(text="Sorry, you have nothing in your cart please order somthing")

# Main window
window = tk.Tk()
window.title("Macca's Order System")
window.geometry("920x350")
window.config(bg="black")

# Labels
label_1 = tk.Label(window, text="", 
                font=('Comic Sans MS', 30), fg='green', bg='black')
label_1.pack(pady=10)
animate_typing_text(label_1, "Welcome to Macca's! Here's our menu:", delay_ms=80, seen=True, delay_in_ms=0)

label_2 = tk.Label(window, text="", #displays the menue
                font=('Comic Sans MS', 25), fg='green', bg='black')
label_2.pack(pady=10)
animate_typing_text(label_2, ", ".join(menu), 50, delay_in_ms=4000, seen=True)

# get the input from the user is a box they can type in
entry = tk.Entry(window, font=('Comic Sans MS', 25), bg='black', fg='#25d000', width=15)
entry.pack(pady=10)

# alows the enter key to work as if it is the submit button
entry.bind("<Return>", submit_item)

# Buttons
button_frame = tk.Frame(window, bg='black')
button_frame.pack()

tk.Button(button_frame, text='Submit', command=submit_item, font=('Comic Sans MS', 15), width=10).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text='Delete', command=delete_text, font=('Comic Sans MS', 15), width=10).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text='check out', command=check_out, font=('Comic Sans MS', 15), width=10).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text="Delete item from cart", command=remove_item_from_cart, font=('Comic Sans MS', 15), width=20).pack(side=tk.LEFT, padx=5)

# Output label
output_label = tk.Label(window, text="", font=('Comic Sans MS', 20), fg='green', bg='black')
output_label.pack(pady=20)

window.mainloop()