import pytest
from moccasin.boa_tools import VyperContract
from src import basic_nft

PUG_URI = "QmW16U98JrY9HBY36rQtUuUtDnm6LdEeNdAAggmrx3thMa"
ANOTHER_URI = "QmAnotherNFTTokenURI"

@pytest.fixture
def deploy_basic_nft():
    contract: VyperContract = basic_nft.deploy()
    return contract

def test_constants(deploy_basic_nft):
    nft = deploy_basic_nft
    assert nft.BASE_URI() == "ipfs://"

def test_mint_single_nft(deploy_basic_nft):
    nft = deploy_basic_nft
    nft.mint(PUG_URI)

    token_id = 0
    owner = nft.ownerOf(token_id)
    assert owner is not None

    # uri = nft.tokenURI(token_id)
    # assert uri == PUG_URI

    assert nft.counter() == 1

def test_mint_multiple_nfts(deploy_basic_nft):
    nft = deploy_basic_nft

    nft.mint(PUG_URI)
    # assert nft.tokenURI(0) == PUG_URI
    assert nft.counter() == 1

    nft.mint(ANOTHER_URI)
    # assert nft.tokenURI(1) == ANOTHER_URI
    assert nft.counter() == 2


def test_owner_of_tokens(deploy_basic_nft):
    nft = deploy_basic_nft
    nft.mint(PUG_URI)
    nft.mint(ANOTHER_URI)
    
    # Both tokens should have owners (usually deployer account)
    owner0 = nft.ownerOf(0)
    owner1 = nft.ownerOf(1)
    assert owner0 is not None
    assert owner1 is not None

