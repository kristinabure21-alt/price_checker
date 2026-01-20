import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

def main() -> None:
    logging.info("Starting price checker application.")
    
    

    logging.info("Price checker application finished.")

if __name__ == "__main__":
    main()