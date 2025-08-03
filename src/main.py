from ecom_opt.crew import EcomOpt

def run_optimizer(product_url: str) -> str:
    print(f"\n🚀 Optimizing: {product_url}\n")
    try:
        result = EcomOpt().run(product_url)
        return result
    except Exception as e:
        return f"❌ Error during optimization: {e}"

# ✅ This part ensures CLI runs only when you run this file directly
if __name__ == "__main__":
    output = run_optimizer("https://example.com")
    print(output)
