import base64
from src import mood_nft

def deploy_mood():
    happy_svg_uri = ""
    sad_svg_uri = ""

    with open ('image/happy.svg', "r") as fs:
        happy_svg = fs.read()
        # print(happy_svg)
        happy_svg_uri = svg_to_base64_uri(happy_svg)
        # print(happy_svg_uri)
    with open ('image/sad.svg', 'r') as fs:
        sad_svg = fs.read()
        sad_svg_uri = svg_to_base64_uri(sad_svg)
        # print(sad_svg_uri)

    mood_contract = mood_nft.deploy(happy_svg_uri, sad_svg_uri)
    mood_contract.mint()
    mood_contract.flip(0)
    print(f'TokenURI : {mood_contract.tokenURI(0)}')



def moccasin_main():
    deploy_mood()

def svg_to_base64_uri(svg):
    svg_data = svg.encode('utf-8')
    base64_svg = base64.b64encode(svg_data).decode('utf-8')
    return f"data:image/svg+xml;base64,{base64_svg}"



