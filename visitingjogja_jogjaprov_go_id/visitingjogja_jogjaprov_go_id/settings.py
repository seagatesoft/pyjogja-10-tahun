BOT_NAME = "visitingjogja_jogjaprov_go_id"

SPIDER_MODULES = ["visitingjogja_jogjaprov_go_id.spiders"]
NEWSPIDER_MODULE = "visitingjogja_jogjaprov_go_id.spiders"

ADDONS = {
    "scrapy_poet.Addon": 300,
}

SCRAPY_POET_DISCOVER = [
    "visitingjogja_jogjaprov_go_id.pages",
]

ROBOTSTXT_OBEY = False
CONCURRENT_REQUESTS = 2
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1
DOWNLOAD_TIMEOUT = 45
FEED_EXPORT_ENCODING = "utf-8"
