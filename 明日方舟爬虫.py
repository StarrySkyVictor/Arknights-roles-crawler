from playwright.sync_api import sync_playwright
import pandas as pd

def scrape_prts_characters():
    characters_infos = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # 改为 True 即可无界面运行
        page = browser.new_page()
        page.goto("https://prts.wiki/w/%E5%B9%B2%E5%91%98%E4%B8%80%E8%A7%88#?rarity=1-6")
      # 六星干员
        # 等待过滤结果加载
        page.wait_for_selector("#filter-result")

        # 点击下拉框并选择第3个选项（200代表显示全部）
        page.get_by_role("combobox").nth(1).select_option("200")

        try:
            # 等待页面出现目标元素
            page.wait_for_selector(".long-container", timeout=20000)
        except TimeoutError:
            print("❌ 等待超时：页面中未找到 .long-container 元素。")
            browser.close()
            return
        
        # 获取所有 class="long-container" 的元素
        elements = page.locator(".long-container")

        count = elements.count()
        print(f"共有 {count} 个角色")

        for i in range(1, count + 1):
            try:
                base_xpath = f'//*[@id="filter-result"]/div[{i}]'
                if not page.locator(base_xpath).is_visible():
                    continue

                characters_info = {}
                characters_info['姓名'] = page.locator(f'{base_xpath}/div[2]/div/a/div').inner_text()
                characters_info['子职业'] = page.locator(f'{base_xpath}/div[3]/div/div[1]').inner_text()
                characters_info['势力'] = page.locator(f'{base_xpath}/div[3]/div/div[2]').inner_text()
                characters_info['出生地'] = page.locator(f'{base_xpath}/div[3]/div/div[3]').inner_text()
                characters_info['种族'] = page.locator(f'{base_xpath}/div[3]/div/div[4]').inner_text()
                characters_info['生命值'] = page.locator(f'{base_xpath}/div[4]/div[1]').inner_text()
                characters_info['攻击'] = page.locator(f'{base_xpath}/div[4]/div[2]').inner_text()
                characters_info['防御'] = page.locator(f'{base_xpath}/div[4]/div[3]').inner_text()
                characters_info['法术抗性'] = page.locator(f'{base_xpath}/div[4]/div[4]').inner_text()
                characters_info['再部署时间'] = page.locator(f'{base_xpath}/div[5]/div[1]').inner_text()
                characters_info['部署费用'] = page.locator(f'{base_xpath}/div[5]/div[2]').inner_text()
                characters_info['阻挡'] = page.locator(f'{base_xpath}/div[5]/div[3]').inner_text()
                characters_info['攻击间隔'] = page.locator(f'{base_xpath}/div[5]/div[4]').inner_text()
                characters_info['性别'] = page.locator(f'{base_xpath}/div[6]/div[1]').inner_text()
                characters_info['位置'] = page.locator(f'{base_xpath}/div[6]/div[2]').inner_text()

                # ✅ 修正：获取方式（可能多个）
                obtain_locator = page.locator(f'{base_xpath}/div[7]/div')
                obtains = obtain_locator.all_inner_texts()
                characters_info['获取方式'] = ', '.join(obtains)

                # ✅ 修正：标签（可能多个）
                tag_locator = page.locator(f'{base_xpath}/div[8]/div')
                tags = tag_locator.all_inner_texts()
                characters_info['标签'] = ', '.join(tags)

                characters_infos.append(characters_info)

            except Exception as e:
                print(f"获取第 {i} 个元素的信息时出错: {e}")
                continue

        browser.close()

    # 转换为 DataFrame
    df = pd.DataFrame(characters_infos)
    # df.to_excel("明日方舟角色信息.xlsx", index=False)
    print(df)

if __name__ == "__main__":
    scrape_prts_characters()
