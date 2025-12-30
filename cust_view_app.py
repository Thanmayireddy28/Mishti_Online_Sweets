import gradio as gr
import pandas as pd
import requests
from supabase import create_client, Client

# --- 1. CONFIGURATION & ASSETS ---
URL = "https://qkrxwxzhvcmarkqhidge.supabase.co"
KEY = "sb_publishable_SNki7mtIlwLoIHfTrLh69g_o1Yz0Ed1"
supabase: Client = create_client(URL, KEY)

CSS_URL = "https://raw.githubusercontent.com/Thanmayireddy28/Mishti_Online_Sweets/refs/heads/main/style.css"
LOGO_URL = "https://raw.githubusercontent.com/Thanmayireddy28/Mishti_Online_Sweets/main/Gemini_Generated_Image_22ht222ht222ht22.png"

# Fetch custom CSS from GitHub
try:
    mishtee_css = requests.get(CSS_URL).text
except Exception:
    mishtee_css = ""

# --- 2. BACKEND FUNCTIONS ---

def get_customer_data(phone_number):
    """Retrieves greeting and order history."""
    if not phone_number or not phone_number.startswith('9'):
        return "Please enter a valid mobile number starting with 9.", pd.DataFrame()

    # Fetch Customer Name
    cust_resp = supabase.table("customers").select("full_name").eq("phone", phone_number).execute()
    
    if not cust_resp.data:
        return "Namaste! Welcome to MishTee-Magic. We've created an account for your journey.", pd.DataFrame()

    cust_name = cust_resp.data[0]['full_name']
    greeting = f"## Namaste, {cust_name} ji! \n### Great to see you again."

    # Fetch Order History with Join
    order_resp = supabase.table("orders").select(
        "order_id, order_date, qty_kg, status, products(sweet_name, variant_type)"
    ).eq("cust_phone", phone_number).execute()

    if not order_resp.data:
        return greeting, pd.DataFrame(columns=["Order ID", "Date", "Product", "Variant", "Status"])

    flat_orders = [{
        "Order ID": r['order_id'],
        "Date": r['order_date'],
        "Product": r['products']['sweet_name'],
        "Variant": r['products']['variant_type'],
        "Status": r['status']
    } for r in order_resp.data]

    return greeting, pd.DataFrame(flat_orders)

def get_trending_data():
    """Identifies top products by sales volume."""
    resp = supabase.table("orders").select("qty_kg, products(sweet_name, variant_type)").execute()
    if not resp.data:
        return pd.DataFrame()

    df = pd.json_normalize(resp.data)
    trending_df = df.groupby(['products.sweet_name', 'products.variant_type'])['qty_kg'].sum().reset_index()
    trending_df.columns = ['Product', 'Variant', 'Total Sold (kg)']
    return trending_df.sort_values(by='Total Sold (kg)', ascending=False).head(4)

# --- 3. UI ASSEMBLY (GRADIO) ---

with gr.Blocks(css=mishtee_css, title="MishTee-Magic") as demo:
    
    # Header Section
    with gr.Column():
        gr.HTML(f"""
            <div style="text-align: center; padding: 30px 0;">
                <img src="{LOGO_URL}" width="220px" style="margin-bottom: 10px;">
                <h2 style="font-family: 'Playfair Display', serif; letter-spacing: 3px;">PURE SOUL. GOLDEN TASTE.</h2>
                <p style="color: #666; font-style: italic;">Artisanal. A2 Purity. Health-First.</p>
            </div>
        """)

    # Welcome & Login Logic
    with gr.Row():
        with gr.Column(scale=1): pass
        with gr.Column(scale=2):
            phone_input = gr.Textbox(label="Customer Mobile", placeholder="e.g. 9876543210")
            login_btn = gr.Button("REVEAL THE MAGIC", variant="primary")
            greeting_output = gr.Markdown(value="Enter your number to view your heirloom collection.")
        with gr.Column(scale=1): pass

    gr.HTML("<hr style='border: 0.1px solid #C06C5C; opacity: 0.2; margin: 30px 0;'>")

    # Tabbed Interface for Cleanliness
    with gr.Tabs():
        with gr.TabItem("MY ORDER HISTORY"):
            history_table = gr.Dataframe(
                headers=["Order ID", "Date", "Product", "Variant", "Status"],
                interactive=False
            )
            
        with gr.TabItem("TRENDING TODAY"):
            gr.Markdown("### Most Loved Artisanal Creations")
            trending_table = gr.Dataframe(interactive=False)

    # Triggering the Magic
    def sync_portal(phone):
        greeting, history = get_customer_data(phone)
        trending = get_trending_data()
        return greeting, history, trending

    login_btn.click(
        fn=sync_portal, 
        inputs=[phone_input], 
        outputs=[greeting_output, history_table, trending_table]
    )

# --- 4. EXECUTION ---
if __name__ == "__main__":
    demo.launch()
