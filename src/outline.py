import requests
import re

Feed_url = "https://outlinekeys.com"
Outline_Feeds = requests.get(Feed_url)
Acc_Key_IDs = re.findall(r'\/key\/(\d+)', Outline_Feeds.text)

for Id in Acc_Key_IDs:
    Acc_Key_url = "https://outlinekeys.com/key/" + Id + "/"
    Acc_key_result = requests.get(Acc_Key_url)
    Acc_Key = re.findall(r'<textarea.*>(.*\/\/.*)<\/textarea>', Acc_key_result.text)
    Acc_Key_Country = re.findall(r'.*#(.*)%.*#', Acc_Key[0])
    print(Acc_Key_Country[0], ":" ,Acc_Key[0])

# for Id in Acc_Key_IDs:
#     Acc_Key_url = f"https://outlinekeys.com/key/{Id}/"
#     Acc_key_result = requests.get(Acc_Key_url)
    
#     # Check if we actually found keys
#     keys = re.findall(r'<textarea.*>(.*\/\/.*)<\/textarea>', Acc_key_result.text)
    
#     if keys:
#         current_key = keys[0]
#         # Use a non-greedy match or check if country exists
#         countries = re.findall(r'#(.*?)%', current_key)
        
#         country_name = countries[0] if countries else "Unknown"
#         print(f"{country_name} : {current_key}")
        
# Germany : vless://2f60be6f-be0c-48b4-9772-b56f42b51ba1@5.75.202.97:2052#Germany%20#32307%20/%20OutlineKeys.com
# Germany : vless://2f60be6f-be0c-48b4-9772-b56f42b51ba1@91.98.30.139:2052#Germany%20#32306%20/%20OutlineKeys.com
# Germany : vless://3d389a6c-9ba8-40f2-9d96-2a6d3f9f92bc@82.26.150.12:2053#Germany%20#32305%20/%20OutlineKeys.com
# Finland : vless://a41550c8-daee-4f2c-b5a8-e66b314c99b1@45.144.53.166:443#Finland%20#32304%20/%20OutlineKeys.com
# Germany : vless://2f60be6f-be0c-48b4-9772-b56f42b51ba1@46.224.149.168:2052#Germany%20#32303%20/%20OutlineKeys.com
# Germany : vless://2f60be6f-be0c-48b4-9772-b56f42b51ba1@46.224.146.195:2052#Germany%20#32302%20/%20OutlineKeys.com
# Germany : vless://2f60be6f-be0c-48b4-9772-b56f42b51ba1@46.224.56.108:2052#Germany%20#32301%20/%20OutlineKeys.com
# United States : vless://5886b978-b080-4612-b420-4d829080561d@104.21.36.87:443#United States%20#32300%20/%20OutlineKeys.com
# United Kingdom : vless://ed4d4a81-b7e3-4a91-92af-e44248ff432b@142.93.33.103:10871#United Kingdom%20#32299%20/%20OutlineKeys.com
# Spain : vless://bcfd2b93-4dfd-42b5-9001-11e14c255761@38.180.53.202:443#Spain%20#32298%20/%20OutlineKeys.com
# Netherlands : vless://1a539db6-d162-42f4-9b56-687bd57bfbc2@45.8.144.198:443#Netherlands%20#32297%20/%20OutlineKeys.com    
# Germany : vless://bae29f4e-017c-4462-bdb2-2c86f64a74fd@91.107.243.172:58811#Germany%20#32296%20/%20OutlineKeys.com        
# United Kingdom : vless://e80f946d-0f7e-4ee6-a9d5-d52516c9f672@198.244.141.25:25376#United Kingdom%20#32295%20/%20OutlineKeys.com
# Finland : vless://bcfd2b93-4dfd-42b5-9001-11e14c255761@38.244.193.145:443#Finland%20#32294%20/%20OutlineKeys.com
# Finland : vless://47867494-9509-4c32-a90a-e9253b033279@65.109.217.108:443#Finland%20#32293%20/%20OutlineKeys.com
# Finland : vless://8dcd069a-21b4-487c-9d05-14b5be3b438a@185.109.21.54:13316#Finland%20#32292%20/%20OutlineKeys.com
# Estonia : trojan://tunnel-astrovpn_official@5.188.200.224:8441#Estonia%20#32291%20/%20OutlineKeys.com
# Finland : vless://9a2fd84d-6ccb-4030-a340-65de7439b49e@89.35.119.47:33971#Finland%20#32290%20/%20OutlineKeys.com
# Netherlands : vless://bcfd2b93-4dfd-42b5-9001-11e14c255761@38.180.99.195:443#Netherlands%20#32289%20/%20OutlineKeys.com
# Latvia : vless://06babfd1-1af2-4db4-a485-cdf404ce80a9@62.192.174.198:47256#Latvia%20#32288%20/%20OutlineKeys.com