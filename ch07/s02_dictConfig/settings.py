LOG_CONFIG = {
    "version" : 1,
    "loggers" : {
        "" : { # root loggers
            "handlers" : ["default"],
            "level" : "WARNING",
            "propagate" : False, 
        }, 
        "utils_06.minimath" : {
        "handlers" : ["fileHandler", "default"],
        "level" : "DEBUG", 
        "propagate" : False,
        }, 
        "__main__" : {
            "handlers" : ["default"],
            "level" : "DEBUG", 
            "propagate" : False,
        }
    }, 
    "handlers" : {
        "fileHandler" : {
            "class" : "logging.FileHandler", 
            "formatter" : "file_formatter",
            "filename" : "ch07/output/settings.log",
        },
        "default" : {
            "class" : "logging.StreamHandler", 
            "formatter" : "stream_formatter",
        },
    },
    "formatters" : {
        "file_formatter" : {
            "format" : "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        }, 
        "stream_formatter" : {
            "format" : "%(asctime)s - %(name)s - %(filename)s - %(lineno)s - %(message)s", 
            "datefmt" : "%a %d %b %Y"
        }, 
    }
}