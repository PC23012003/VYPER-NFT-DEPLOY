from src import basic_nft
from moccasin.boa_tools import VyperContract

PUG_URI = "QmW16U98JrY9HBY36rQtUuUtDnm6LdEeNdAAggmrx3thMa"

def deploy_basic_nft() -> VyperContract:
    contract_nft = basic_nft.deploy()
    print(f'Deployed basic nft to {contract_nft.address}')
    print(f'Deployed basic nft to {contract_nft}')
    # print(contract_nft._vyper_module.functions.keys())
    contract_nft.mint(PUG_URI)
    print(f'MInted Pug NFt with URI {contract_nft.tokenURI(0)}')
    return contract_nft



def moccasin_main():
    deploy_basic_nft()