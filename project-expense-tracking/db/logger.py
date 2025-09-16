import logging as log

def logger_setup(logger_name,log_file='expense_tracking.log',level=log.DEBUG):
    logger = log.getLogger(logger_name)
    logger.setLevel(level)
    # Create custom logger
    logger = log.getLogger(logger_name)
    logger.setLevel(log.DEBUG)
    fileHandler = log.FileHandler(log_file)
    formatter = log.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fileHandler.setFormatter(formatter)
    logger.addHandler(fileHandler)
    return logger