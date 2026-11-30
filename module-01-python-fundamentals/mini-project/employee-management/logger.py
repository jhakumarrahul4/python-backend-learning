import logging

def get_logger():
    logging.basicConfig(
        filename="logs/application.log",
        level=logging.INFO,
        format="%(asctime)s:%(levelname)s:%(message)s",
        filemode='a',
        encoding='utf-8'
    )

    logger = logging.getLogger("employee_managemnt")
    return logger
