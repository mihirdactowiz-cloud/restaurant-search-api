
import requests

def request(url):
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'priority': 'u=0, i',
        'referer': 'https://www.zomato.com/',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
        # 'cookie': 'fbcity=11; fre=0; rd=1380000; zl=en; fbtrack=bc78cb79705a8b8bdad492f0c6fae7fc; ltv=11; lty=11; locus=%7B%22addressId%22%3A0%2C%22lat%22%3A23.042662%2C%22lng%22%3A72.566729%2C%22cityId%22%3A11%2C%22ltv%22%3A11%2C%22lty%22%3A%22city%22%2C%22fetchFromGoogle%22%3Afalse%2C%22dszId%22%3A3720%2C%22fen%22%3A%22Ahmedabad%22%7D; _gid=GA1.2.2009349444.1779773701; _gcl_au=1.1.2107091175.1779773702; _fbp=fb.1.1779773703040.687615060605590915; ak_bmsc=6FC1F247478496D1C068701B218835F6~000000000000000000000000000000~YAAQJRzFF/qhb02eAQAA0EvIYh9dejPiVKpqrzSUivR0oLgFhBB7kEk+dbFkBhjzTPjGs1y7gm+V+A8e4tgEA1pnkMRHTpP+6uGGyMyuAK9k9cUNFhrFq4ENUixNtOHgSEit9KIZTnLRo332TLY0xToRkloSLg0QkcQWfYSydxpwZFd5LJOTFA3Lfj7W74RW2qsLlFHnCWGmLr/4yBDc6KO7ylFpXa0YSDfjnaLN8qDmy1yGRtm0F+Efxw7Lpe44FOuePFFsB8bk1zc4YVwC/uw8Xb4NEczgMoLE1yQrHWxwGVEIUQf5Xq8bWm2zpp9OvUax6OUo/K7VCl+yYJmORlTcxlCEdLeWJ2FCIs4psLB+AbivhjZAx/4MBGM2Nq1YG6gDm85RLb5fvo/yZw==; disableOpenApp=true; noamc=true; PHPSESSID=b87b0cfb2d62d97ce8bc265248e3884f; csrf=2d834f804e7424e2619d02d4796095ca; expab=1; session_id=277977456492a-6232-4de5-8ea6-0ff4ce8c152d; dpr=2; _ga=GA1.1.980639559.1779773701; g_state={"i_l":0,"i_ll":1779774605754,"i_b":"a6r3dbgU4DUOK7GTVIgDy2rZ0/UvmMG2V6V0ywgK9RQ","i_e":{"enable_itp_optimization":0},"i_et":1779773702961}; _ga_2XVFHLPTVP=GS2.1.s1779773702$o1$g1$t1779774651$j60$l0$h0; _ga_2NKE6R5GNY=GS2.2.s1779773702$o1$g1$t1779774651$j60$l0$h0; _ga_X6B66E85ZJ=GS2.2.s1779773702$o1$g1$t1779774651$j60$l0$h0; AWSALBTG=o8Fa6JeE4yDpp3xM9KsDyquuj1cj5TDRk2t0BCTna9fhA4IiwR6ITjcEKY7rRFLeZIVqkVU6tTFxjjkQ9TP8PF4FqouhxeubtDuEJyIVNDF2GnCEN8g3HeeaesDOhOriFBazB4b0xDfPhW5bu6E2pn45a5ahe6uPPSwFMxmDbMlF; AWSALBTGCORS=o8Fa6JeE4yDpp3xM9KsDyquuj1cj5TDRk2t0BCTna9fhA4IiwR6ITjcEKY7rRFLeZIVqkVU6tTFxjjkQ9TP8PF4FqouhxeubtDuEJyIVNDF2GnCEN8g3HeeaesDOhOriFBazB4b0xDfPhW5bu6E2pn45a5ahe6uPPSwFMxmDbMlF; _dd_s=aid=d75a45f7-6f94-4a7c-bf50-def23b4422c3&rum=0&expire=1779775631137',
    }

    response = requests.get(url,headers=headers)

    if response.status_code == 200 :
        return {
            'response':response.text,
            'error':None
        }
    else:
        return {
            'error':"Error found in request"
        }
    
