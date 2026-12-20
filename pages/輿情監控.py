from snscrape.modules.twitter import TwitterSearchScraper

class SocialMonitor:
    def track_keywords(self, keywords):
        for keyword in keywords:
            scraper = TwitterSearchScraper(f'{keyword} site:mall.com')
            for tweet in scraper.get_items():
                if self._is_valid_report(tweet):
                    self._process_report(tweet.content)
    
    def _is_valid_report(self, tweet):
        # 驗證舉報者可信度
        return (tweet.user.followersCount > 1000 and 
               tweet.likeCount > 50 and
               not tweet.user.suspended)
    
    def _process_report(self, content):
        # 提取商品ID并加入復核隊列
        item_id = extract_item_id(content)
        ComplianceQueue.add(item_id, source='social')
