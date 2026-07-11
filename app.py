import streamlit as st

st.set_page_config(page_title="Serial Missing Checker", layout="centered")
st.title("🔍 Serial Number Missing Checker")

st.write(
    """
    **How this works**
    1. Paste serial numbers
    2. Enter expected missing count
    3. If needed, provide start/end serials
    """
)

# ------------------ Input ------------------
raw_serials = st.text_area(
    "📋 Paste Serial Numbers",
    height=200,
    placeholder="Example:\n1001\n1002\n1004\n1005"
)

expected_missing = st.number_input(
    "🔢 Expected Missing Serial Count",
    min_value=0,
    step=1
)

# ------------------ Helper ------------------
def parse_serials(text):
    for sep in [",", "\n", "\t", " "]:
        text = text.replace(sep, ",")
    nums = []
    for s in text.split(","):
        s = s.strip()
        if s.isdigit():
            nums.append(int(s))
    return sorted(set(nums))

# ------------------ Logic ------------------
if raw_serials.strip():
    serials = parse_serials(raw_serials)

    if len(serials) < 2:
        st.warning("Please enter at least two valid serial numbers.")
        st.stop()

    st.success(f"✅ {len(serials)} serials detected")

    min_serial = min(serials)
    max_serial = max(serials)

    internal_missing = sorted(
        set(range(min_serial, max_serial + 1)) - set(serials)
    )

    st.subheader("🔍 Initial Analysis")
    st.write(f"Detected internal missing count: **{len(internal_missing)}**")

    # ---------- Decision ----------
    if len(internal_missing) == expected_missing:
        st.success("✅ Missing serials identified inside the range")

        result = internal_missing

    else:
        st.warning(
            "⚠️ Missing count does not match.\n"
            "Serials may be missing at the **start or end**."
        )

        st.subheader("📌 Please provide full range")

        start_serial = st.number_input(
            "Start Serial Number",
            value=min_serial,
            step=1
        )

        end_serial = st.number_input(
            "End Serial Number",
            value=max_serial,
            step=1
        )

        if start_serial >= end_serial:
            st.error("Start serial must be less than end serial.")
            st.stop()

        full_missing = sorted(
            set(range(int(start_serial), int(end_serial) + 1)) - set(serials)
        )

        if len(full_missing) != expected_missing:
            st.error(
                f"❌ Expected {expected_missing} missing, "
                f"but found {len(full_missing)}"
            )
            st.stop()

        st.success("✅ Missing serials identified using full range")
        result = full_missing

    # ------------------ Output ------------------
    st.subheader("📊 Final Report")

    st.write(f"**Missing Count:** {len(result)}")

    st.text_area(
        "📄 Missing Serials (Copy & Paste)",
        value="\n".join(str(s) for s in result),
        height=250
    )

    if not result:
        st.success("✅ No missing serials detected!")

else:
    st.info("Paste serial numbers to start.")