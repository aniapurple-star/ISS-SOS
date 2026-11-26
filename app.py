import pandas as pd
import streamlit as st

# Page configuration for mobile view
st.set_page_config(
    page_title="Store Shelf Allocation", page_icon="📦", layout="centered"
)

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("master_data.csv")

df = load_data()

st.title("🛍️ Direct Salesman SOS Dashboard")
st.markdown("Select your route and outlet to view SKU allocations.")

# 1. DS Name Dropdown
ds_list = sorted(df["DS Name"].dropna().unique())
selected_ds = st.selectbox("Select DS Name", ds_list)

# 2. Beat Dropdown (Filtered by selected DS)
filtered_beats = df[df["DS Name"] == selected_ds]
beat_list = sorted(filtered_beats["Beat"].dropna().unique())
selected_beat = st.selectbox("Select Beat", beat_list)

# 3. Outlet Dropdown (Filtered by DS and Beat)
filtered_outlets = df[
    (df["DS Name"] == selected_ds) & (df["Beat"] == selected_beat)
]
outlet_list = sorted(filtered_outlets["Outlet Name"].dropna().unique())
selected_outlet = st.selectbox("Select Outlet Name", outlet_list)

# 4. Category Dropdown (Filtered by Outlet)
filtered_cats = df[df["Outlet Name"] == selected_outlet]
cat_list = sorted(filtered_cats["Category"].dropna().unique())
selected_cat = st.selectbox("Select Category", cat_list)

# Final filtered data matching all dropdowns
final_df = df[
    (df["DS Name"] == selected_ds)
    & (df["Beat"] == selected_beat)
    & (df["Outlet Name"] == selected_outlet)
    & (df["Category"] == selected_cat)
]

st.divider()
st.subheader(f"Requirements for: {selected_outlet}")

# Display only the 4 required output columns
if not final_df.empty:
    display_df = final_df[
        [
            "MSKU Code",
            "Required Front Facings",
            "Pieces per Facing",
            "Required MSU Pieces",
        ]
    ]
    st.dataframe(display_df, hide_index=True, use_container_width=True)
else:
    st.warning("No allocations found for this selection.")