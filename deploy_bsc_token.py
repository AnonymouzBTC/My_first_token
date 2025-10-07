from web3 import Web3
from solcx import compile_source, install_solc

# Install Solidity compiler
install_solc('0.8.20')

# Connect to BSC Testnet
bsc_testnet_url = "https://data-seed-prebsc-1-s1.binance.org:8545/"
w3 = Web3(Web3.HTTPProvider(bsc_testnet_url))
assert w3.isConnected(), "❌ Connection failed"

# Your wallet info (Testnet MetaMask)
my_address ="0x21932f56A18eb92381B39814EFD3Df45E98f119f"
private_key = "kick sentence odor seed wrong ten gun skate captain empty need receive"

# Solidity ERC-20 contract
contract_source = '''
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";

contract MyBscToken is ERC20 {
    constructor(uint256 initialSupply) ERC20("MyBscToken", "MBT") {
        _mint(msg.sender, initialSupply * (10 ** decimals()));
    }
}
'''

# Compile contract
compiled_sol = compile_source(contract_source, output_values=['abi', 'bin'])
contract_interface = compiled_sol['<stdin>:MyBscToken']
MyBscToken = w3.eth.contract(abi=contract_interface['abi'], bytecode=contract_interface['bin'])

# Build transaction
initial_supply = 1000000  # 1 million tokens
nonce = w3.eth.get_transaction_count(my_address)
transaction = MyBscToken.constructor(initial_supply).buildTransaction({
    'from': my_address,
    'nonce': nonce,
    'gas': 5000000,
    'gasPrice': w3.toWei('10', 'gwei')
})

# Sign & send transaction
signed_txn = w3.eth.account.sign_transaction(transaction, private_key=private_key)
tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
print("Transaction sent. Waiting for confirmation...")

# Wait for receipt
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print(f"✅ Token deployed! Contract address: {tx_receipt.contractAddress}")
