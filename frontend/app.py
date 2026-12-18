
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Smart Canteen",
    page_icon="🍔",
    layout="wide"
)

IMAGE_DIR = Path(__file__).parent / "images"

# name, category, price, image filename
MENU = [
    ("Lays Chips", "Snacks", 20, "lays_chips.jpg"),
    ("Kurkure Masala Munch", "Snacks", 20, "kurkure_masala_munch.jpg"),
    ("Bingo Chips", "Snacks", 20, "bingo_chips.jpg"),
    ("Cheese Nachos", "Snacks", 40, "nachos_cheese.jpg"),
    ("Popcorn", "Snacks", 30, "popcorn.jpg"),
    ("Banana Chips", "Snacks", 30, "banana_chips.jpg"),
    ("Masala Peanuts", "Snacks", 25, "masala_peanuts.jpg"),
    ("Potato Chips", "Snacks", 20, "potato_chips.jpg"),

    ("Veg Puff", "Bakery", 20, "veg_puff.jpg"),
    ("Egg Puff", "Bakery", 25, "egg_puff.jpg"),
    ("Paneer Puff", "Bakery", 30, "paneer_puff.jpg"),
    ("Chicken Puff", "Bakery", 35, "chicken_puff.jpg"),
    ("Veg Sandwich", "Bakery", 50, "veg_sandwich.jpg"),
    ("Grilled Sandwich", "Bakery", 60, "grilled_sandwich.jpg"),
    ("Jam Bun", "Bakery", 20, "jam_bun.jpg"),

    ("Coca Cola", "Drinks", 40, "coca_cola.jpg"),
    ("Sprite", "Drinks", 40, "sprite.jpg"),
    ("Thums Up", "Drinks", 40, "thums_up.jpg"),
    ("Fanta", "Drinks", 40, "fanta.jpg"),
    ("Orange Juice", "Drinks", 50, "orange_juice.jpg"),
    ("Mango Juice", "Drinks", 50, "mango_juice.jpg"),
    ("Lime Soda", "Drinks", 35, "lime_soda.jpg"),
    ("Mineral Water", "Drinks", 20, "bisleri_water.jpg"),
    ("Badam Milk", "Drinks", 40, "badam_milk.jpg"),
    ("Chocolate Milkshake", "Drinks", 70, "chocolate_milkshake.jpg"),
    ("Cold Coffee", "Drinks", 60, "cold_coffee.jpg"),
    ("Strawberry Milkshake", "Drinks", 70, "strawberry_milkshake.jpg"),

    ("Vanilla Ice Cream", "Ice Cream", 40, "vanilla_ice_cream.jpg"),
    ("Chocolate Ice Cream", "Ice Cream", 50, "chocolate_ice_cream.jpg"),
    ("Chocolate Cone", "Ice Cream", 40, "chocolate_cone.jpg"),
    ("Kulfi", "Ice Cream", 25, "kulfi.jpg"),
    ("Pista Kulfi", "Ice Cream", 35, "pista_kulfi.jpg"),

    ("Veg Fried Rice", "Rice", 80, "veg_fried_rice.jpg"),
    ("Egg Fried Rice", "Rice", 90, "egg_fried_rice.jpg"),
    ("Chicken Fried Rice", "Rice", 110, "chicken_fried_rice.jpg"),
    ("Paneer Fried Rice", "Rice", 100, "paneer_fried_rice.jpg"),
    ("Veg Pulao", "Rice", 80, "veg_pulao.jpg"),
    ("Chicken Biryani", "Rice", 130, "chicken_biryani.jpg"),
    ("Veg Biryani", "Rice", 100, "veg_biryani.jpg"),
    ("Jeera Rice", "Rice", 75, "jeera_rice.jpg"),
    ("Curd Rice", "Rice", 60, "curd_rice.jpg"),

    ("Veg Noodles", "Noodles", 80, "veg_noodles.jpg"),
    ("Egg Noodles", "Noodles", 90, "egg_noodles.jpg"),
    ("Chicken Noodles", "Noodles", 110, "chicken_noodles.jpg"),
    ("Schezwan Noodles", "Noodles", 100, "schezwan_noodles.jpg"),
    ("Hakka Noodles", "Noodles", 90, "hakka_noodles.jpg"),

    ("Veg Momos", "Snacks", 60, "veg_momos.jpg"),
    ("Masala Dosa", "South Indian", 60, "masala_dosa.jpg"),
    ("Medu Vada", "South Indian", 30, "medu_vada.jpg"),
    ("Veg Burger", "Fast Food", 60, "veg_burger.jpg"),
    ("Chicken Burger", "Fast Food", 90, "chicken_burger.jpg"),
    ("Veg Pizza", "Fast Food", 100, "veg_pizza.jpg"),
    ("Cheese Pizza", "Fast Food", 130, "cheese_pizza.jpg"),
    ("Tea", "Beverages", 15, "tea.jpg"),
    ("Coffee", "Beverages", 20, "coffee.jpg"),
]

# Only use files that really exist.
MENU = [item for item in MENU if (IMAGE_DIR / item[3]).is_file()]

if "cart" not in st.session_state:
    st.session_state.cart = {}

# ---------------- CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

.stApp {
    background: #f5f6f8;
    color: #222;
}

.block-container {
    max-width: 1450px;
    padding-top: 15px;
}

.brand {
    background: white;
    padding: 14px 22px;
    border-radius: 12px;
    border: 1px solid #eee;
    margin-bottom: 15px;
}

.brand h2 {
    color: #ed6426;
    margin: 0;
    font-size: 26px;
}

.hero {
    background: linear-gradient(110deg, #e95420, #ff873c);
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 18px;
}

.hero h2 {
    color: white;
    margin: 0;
    font-size: 25px;
}

.hero p {
    color: white;
    margin: 5px 0 0;
}

div[data-testid="stTextInput"] input {
    background: white !important;
    color: black !important;
    border: 1px solid #ddd !important;
    border-radius: 8px !important;
    height: 43px;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #777 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: white !important;
    color: black !important;
}

.food-name {
    font-size: 14px;
    font-weight: 750;
    color: #222;
}

.food-category {
    font-size: 11px;
    color: #888;
}

.food-price {
    font-size: 16px;
    font-weight: 800;
    color: #222;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border: 1px solid #e9e9e9;
    border-radius: 11px;
}

div.stButton > button {
    border: 1px solid #ed6426;
    color: #e65b20;
    background: white;
    border-radius: 7px;
    font-weight: 700;
    min-height: 34px;
}

div.stButton > button:hover {
    background: #fff0e8;
    color: #d94e15;
}

div.stButton > button[kind="primary"] {
    background: #ed6426;
    color: white;
    border: none;
}

.cart-heading {
    font-size: 21px;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="brand">
    <h2>Smart Canteen</h2>
    <span style="color:#777;font-size:12px">
        Your campus food, just a click away
    </span>
</div>

<div class="hero">
    <h2>Hungry? Let's fix that.</h2>
    <p>Choose your favourites and order easily.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SEARCH ----------------

search_col, category_col = st.columns([2.5, 1])

with search_col:
    search = st.text_input(
        "Search",
        placeholder="Search burgers, pizza, drinks...",
        label_visibility="collapsed"
    )

with category_col:
    categories = ["All Categories"] + sorted(set(x[1] for x in MENU))
    selected_category = st.selectbox(
        "Category",
        categories,
        label_visibility="collapsed"
    )

if search.strip():
    filtered = [
        x for x in MENU
        if search.lower() in x[0].lower()
        or search.lower() in x[1].lower()
    ]
else:
    filtered = MENU if selected_category == "All Categories" else [
        x for x in MENU if x[1] == selected_category
    ]

if search.strip() and selected_category != "All Categories":
    filtered = [x for x in filtered if x[1] == selected_category]

# ---------------- MENU AND CART ----------------

menu_col, cart_col = st.columns([2.6, 1], gap="large")

with menu_col:
    st.markdown("### " + ("Search Results" if search else "Popular Items"))

    # Show 34 items initially; search finds the rest.
    if not search and selected_category == "All Categories":
        filtered = filtered[:34]

    if not filtered:
        st.info("No matching items found.")
    else:
        # Compact two-column food cards.
        for start in range(0, len(filtered), 2):
            pair = filtered[start:start + 2]
            card_columns = st.columns(2, gap="medium")

            for col, item in zip(card_columns, pair):
                name, category, price, filename = item

                with col:
                    with st.container(border=True):
                        image_col, details_col = st.columns([1, 1.5])

                        with image_col:
                            st.image(
                                str(IMAGE_DIR / filename),
                                width=105
                            )

                        with details_col:
                            st.markdown(
                                f'<div class="food-name">{name}</div>'
                                f'<div class="food-category">{category}</div>'
                                f'<div class="food-price">₹{price}</div>',
                                unsafe_allow_html=True
                            )

                            if st.button(
                                "ADD +",
                                key="add_" + filename,
                                use_container_width=True
                            ):
                                st.session_state.cart[name] = (
                                    st.session_state.cart.get(name, 0) + 1
                                )
                                st.rerun()

# ---------------- CART ----------------

with cart_col:
    with st.container(border=True):
        st.markdown(
            '<div class="cart-heading">🛒 Your Cart</div>',
            unsafe_allow_html=True
        )
        st.caption("Your selected items")

        if not st.session_state.cart:
            st.info("Your cart is empty. Add something delicious!")

        else:
            subtotal = 0

            for name in list(st.session_state.cart):
                quantity = st.session_state.cart[name]

                item = next(
                    (x for x in MENU if x[0] == name),
                    None
                )

                if item is None:
                    continue

                price = item[2]
                subtotal += price * quantity

                st.markdown(f"**{name}**")
                st.caption(f"₹{price} × {quantity} = ₹{price * quantity}")

                minus, count, plus, delete = st.columns([1, 1, 1, 1])

                with minus:
                    if st.button("−", key="minus_" + name):
                        if quantity <= 1:
                            del st.session_state.cart[name]
                        else:
                            st.session_state.cart[name] -= 1
                        st.rerun()

                with count:
                    st.write(quantity)

                with plus:
                    if st.button("+", key="plus_" + name):
                        st.session_state.cart[name] += 1
                        st.rerun()

                with delete:
                    if st.button("×", key="delete_" + name):
                        del st.session_state.cart[name]
                        st.rerun()

                st.divider()

            st.markdown(f"**Subtotal: ₹{subtotal}**")
            st.markdown("**Delivery: FREE**")
            st.markdown(f"### Total: ₹{subtotal}")

            if st.button(
                "PLACE ORDER",
                type="primary",
                use_container_width=True
            ):
                st.success("Your cart is ready for checkout!")

            if st.button("CLEAR CART", use_container_width=True):
                st.session_state.cart = {}
                st.rerun()

st.markdown(
    "<center style='color:#999;font-size:11px;padding:25px'>"
    "Smart Canteen • Made for your campus</center>",
    unsafe_allow_html=True
)
