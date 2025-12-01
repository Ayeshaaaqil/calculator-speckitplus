import streamlit as st

def main():
    st.title("Simple Calculator")

    num1 = st.number_input("Enter first number")
    num2 = st.number_input("Enter second number")

    operation = st.selectbox(
        "Select operation",
        ("Add", "Subtract", "Multiply", "Divide")
    )

    result = 0
    if st.button("Calculate"):
        try:
            if operation == "Add":
                result = num1 + num2
            elif operation == "Subtract":
                result = num1 - num2
            elif operation == "Multiply":
                result = num1 * num2
            elif operation == "Divide":
                if num2 == 0:
                    st.error("Cannot divide by zero!")
                    return
                result = num1 / num2
        except TypeError:
            st.error("Please enter valid numbers for calculation.")
            return
        except Exception as e:
            st.error(f"An error occurred: {e}")
            return

        st.success(f"Result: {result}")

if __name__ == "__main__":
    main()