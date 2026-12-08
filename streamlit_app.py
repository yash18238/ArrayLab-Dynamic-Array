import html
import streamlit as st


st.set_page_config(
    page_title="ArrayLab | Dynamic Array Simulator",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------- Session state ----------------------------

def initialize_state():
    defaults = {
        "values": [],
        "capacity": 4,
        "initial_capacity": 4,
        "resize_count": 0,
        "history": ["Welcome to ArrayLab. Insert elements to begin."],
        "status": "Ready. Insert elements to begin.",
        "status_type": "success",
        "highlight_index": -1,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize_state()


def parse_value(raw: str):
    raw = raw.strip()
    if not raw:
        raise ValueError("Enter a value first.")
    if raw.lstrip("+-").isdigit():
        return int(raw)
    try:
        return float(raw)
    except ValueError:
        return raw


def add_log(message: str):
    st.session_state.history.append(message)
    st.session_state.status = message


def insert_value(index: int, value):
    values = st.session_state.values
    size = len(values)
    capacity = st.session_state.capacity
    if not 0 <= index <= size:
        raise IndexError(f"Insert index must be between 0 and {size}.")

    if size == capacity:
        old_capacity = capacity
        capacity *= 2
        st.session_state.capacity = capacity
        st.session_state.resize_count += 1
        event = (
            f"RESIZE: capacity {old_capacity} → {capacity}; "
            f"copied {size} element(s): {values}"
        )
        add_log(event)

    values.insert(index, value)
    add_log(
        f"INSERT: {value!r} at index {index}. "
        f"Size={len(values)}, capacity={st.session_state.capacity}."
    )
    st.session_state.highlight_index = index


def delete_value(index: int):
    values = st.session_state.values
    size = len(values)
    if not 0 <= index < size:
        raise IndexError(f"Delete index must be between 0 and {size - 1}.")
    removed = values.pop(index)
    add_log(
        f"DELETE: removed {removed!r} from index {index}. "
        f"Size={len(values)}, capacity={st.session_state.capacity}."
    )
    st.session_state.highlight_index = -1


def reset_simulator():
    st.session_state.values = []
    st.session_state.capacity = st.session_state.initial_capacity
    st.session_state.resize_count = 0
    st.session_state.history = ["RESET: cleared array; capacity restored to 4."]
    st.session_state.status = "Simulator reset. Size=0, capacity=4."
    st.session_state.status_type = "info"
    st.session_state.highlight_index = -1


# ------------------------------- Styling -------------------------------
st.markdown(
    """
    <style>
      .main .block-container {padding-top: 1.7rem; padding-bottom: 2.5rem;}
      .arraylab-subtitle {color: #9aa9c4; letter-spacing: .12em; font-size: .72rem;
                          font-weight: 700; margin-top: -.5rem;}
      .array-cell {border: 1px solid #3b4962; border-radius: 11px; padding: 12px 7px;
                   min-height: 74px; text-align: center; background: #1b2740;}
      .array-cell.filled {background: #123d37; border: 1px solid #57d6b1;}
      .array-cell.highlight {background: #203c65; border: 2px solid #78aaff;}
      .array-value {font-size: 1rem; font-weight: 700; color: #edf3ff;
                    overflow-wrap: anywhere;}
      .array-index {font-size: .72rem; color: #a0aec5; margin-top: 7px;}
      .section-note {color: #9aa9c4; font-size: .86rem;}
      div[data-testid="stMetric"] {background: #141c30; padding: 13px 15px;
                                    border: 1px solid #26344d; border-radius: 12px;}
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------------- Header --------------------------------
st.title("◈ ArrayLab")
st.markdown(
    '<div class="arraylab-subtitle">DYNAMIC ARRAY SIMULATOR  /  DATA STRUCTURES MINI PROJECT</div>',
    unsafe_allow_html=True,
)
st.write("")

values = st.session_state["values"]
size = len(values)
capacity = st.session_state.capacity
free_slots = capacity - size
utilization = (size / capacity * 100) if capacity else 0

m1, m2, m3, m4 = st.columns(4)
m1.metric("CURRENT SIZE", size)
m2.metric("CAPACITY", capacity)
m3.metric("FREE SLOTS", free_slots)
m4.metric("RESIZE COUNT", st.session_state.resize_count)

# ------------------------------- Sidebar --------------------------------
with st.sidebar:
    st.header("⚙️ Operations")
    st.caption("Indexes are zero-based. Enter numbers or text values.")

    with st.form("insert_form", clear_on_submit=True):
        st.subheader("Insert at index")
        insert_raw = st.text_input("Value", placeholder="e.g. 25 or apple", key="insert_value")
        insert_index_raw = st.text_input(
            "Index (0-based)", value=str(size), key="insert_index", placeholder="0"
        )
        insert_submit = st.form_submit_button("＋ Insert", use_container_width=True)
        if insert_submit:
            try:
                insert_value(int(insert_index_raw.strip()), parse_value(insert_raw))
                st.session_state.status_type = "success"
                st.rerun()
            except (ValueError, IndexError) as exc:
                st.error(str(exc))

    with st.form("append_form", clear_on_submit=True):
        st.subheader("Append to end")
        append_raw = st.text_input("Value to append", placeholder="e.g. 42 or mango", key="append_value")
        append_submit = st.form_submit_button("↳ Append", use_container_width=True)
        if append_submit:
            try:
                insert_value(len(st.session_state.values), parse_value(append_raw))
                st.session_state.status_type = "success"
                st.rerun()
            except (ValueError, IndexError) as exc:
                st.error(str(exc))

    with st.form("delete_form", clear_on_submit=True):
        st.subheader("Delete at index")
        current_size = len(st.session_state.values)
        delete_index_raw = st.text_input(
            "Index to delete", value="0", key="delete_index",
            placeholder="0", disabled=(current_size == 0),
        )
        delete_submit = st.form_submit_button(
            "− Delete", use_container_width=True, disabled=(current_size == 0)
        )
        if delete_submit:
            try:
                delete_value(int(delete_index_raw.strip()))
                st.session_state.status_type = "warning"
                st.rerun()
            except (ValueError, IndexError) as exc:
                st.error(str(exc))

    with st.form("search_form", clear_on_submit=True):
        st.subheader("Search value")
        search_raw = st.text_input("Value to search", placeholder="Enter a value", key="search_value")
        search_submit = st.form_submit_button("⌕ Search", use_container_width=True)
        if search_submit:
            try:
                target = parse_value(search_raw)
                try:
                    found_index = st.session_state.values.index(target)
                except ValueError:
                    found_index = -1
                if found_index == -1:
                    message = f"SEARCH: {target!r} was not found."
                    st.session_state.status_type = "warning"
                else:
                    message = f"SEARCH: {target!r} found at index {found_index}."
                    st.session_state.status_type = "success"
                add_log(message)
                st.session_state.highlight_index = found_index
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))

    st.divider()
    if st.button("▤ Display array", use_container_width=True):
        add_log(f"ARRAY: {st.session_state.values}")
        st.session_state.status_type = "info"
        st.session_state.highlight_index = -1
        st.rerun()

    if st.button("↻ Reset simulator", use_container_width=True, type="secondary"):
        reset_simulator()
        st.rerun()

    st.divider()
    st.markdown("**Growth policy**")
    st.code("When full, capacity doubles\n4 → 8 → 16 → 32 → ...", language="text")
    st.caption("Insert accepts index = size. Delete requires an occupied index.")

# -------------------------- Memory visualization -----------------------
left, right = st.columns([1.35, 1])
with left:
    st.subheader("🧠 Memory visualization")
    st.markdown(
        '<div class="section-note">Filled cells store elements. Empty cells are allocated but unused.</div>',
        unsafe_allow_html=True,
    )
    st.progress(utilization / 100, text=f"Capacity utilization: {utilization:.0f}%")

    storage = values + [None] * free_slots
    cells_per_row = 8
    for row_start in range(0, capacity, cells_per_row):
        row_values = storage[row_start : row_start + cells_per_row]
        cols = st.columns(len(row_values))
        for offset, item in enumerate(row_values):
            index = row_start + offset
            occupied = index < size
            highlighted = index == st.session_state.highlight_index
            css_class = "highlight" if highlighted else ("filled" if occupied else "")
            display_value = html.escape(str(item)[:18]) if occupied else "·"
            with cols[offset]:
                st.markdown(
                    f'<div class="array-cell {css_class}">'
                    f'<div class="array-value">{display_value}</div>'
                    f'<div class="array-index">[{index}]</div></div>',
                    unsafe_allow_html=True,
                )

with right:
    st.subheader("📋 Array details")
    st.write("**Current elements**")
    st.code(repr(values), language="python")
    st.write("**Storage summary**")
    st.write(f"- Occupied slots: **{size}**")
    st.write(f"- Unused allocated slots: **{free_slots}**")
    st.write(f"- Total allocated capacity: **{capacity}**")
    st.write(f"- Resize operations: **{st.session_state.resize_count}**")

# --------------------------------- Log ----------------------------------
st.divider()
st.subheader("📝 Operation log")
status_type = st.session_state.status_type
if status_type == "success":
    st.success(st.session_state.status)
elif status_type == "warning":
    st.warning(st.session_state.status)
else:
    st.info(st.session_state.status)

with st.container(height=250, border=True):
    for entry in reversed(st.session_state.history[-100:]):
        st.text("• " + entry)

st.caption(
    "ArrayLab • Python + Streamlit • Educational simulation of dynamic-array operations; "
    "the visualization does not inspect actual memory addresses."
)
