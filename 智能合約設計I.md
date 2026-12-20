// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ServiceExchange {
    enum ServiceStatus { Pending, InProgress, Completed, Disputed }
    
    struct Service {
        address provider;
        address consumer;
        uint256 price;
        bool useFTC; // 是否使用虚拟货币
        string serviceType; // 清洁/运送等
        ServiceStatus status;
        bytes32 proofHash; // 服务凭证IPFS哈希
    }
    
    mapping(uint256 => Service) public services;
    uint256 public serviceCount;
    
    // 服务状态变更事件
    event ServiceStateChanged(uint256 indexed serviceId, ServiceStatus status);
    
    // 创建服务订单
    function createService(
        address _consumer,
        uint256 _price,
        bool _useFTC,
        string calldata _serviceType
    ) external {
        services[serviceCount] = Service({
            provider: msg.sender,
            consumer: _consumer,
            price: _price,
            useFTC: _useFTC,
            serviceType: _serviceType,
            status: ServiceStatus.Pending,
            proofHash: 0
        });
        serviceCount++;
    }
    
    // 资金托管（法币通过预言机锚定）
    function depositFunds(uint256 serviceId) external payable {
        Service storage s = services[serviceId];
        require(s.status == ServiceStatus.Pending, "Invalid state");
        if(s.useFTC) {
            FTC.transferFrom(msg.sender, address(this), s.price);
        } else {
            require(msg.value == s.price, "Incorrect payment");
        }
        s.status = ServiceStatus.InProgress;
        emit ServiceStateChanged(serviceId, ServiceStatus.InProgress);
    }
    
    // 服务完成确认
    function confirmCompletion(uint256 serviceId, bytes32 _proofHash) external {
        Service storage s = services[serviceId];
        require(msg.sender == s.consumer, "Unauthorized");
        s.proofHash = _proofHash;
        _releasePayment(serviceId);
    }
    
    // 资金释放逻辑
    function _releasePayment(uint256 serviceId) internal {
        Service storage s = services[serviceId];
        s.status = ServiceStatus.Completed;
        if(s.useFTC) {
            FTC.transfer(s.provider, s.price);
        } else {
            payable(s.provider).transfer(s.price);
        }
        _mintServiceNFT(serviceId);
    }
    
    // 生成服务凭证NFT
    function _mintServiceNFT(uint256 serviceId) internal {
        // 调用ERC-721合约铸造NFT
        ServiceNFT.mint(s.provider, s.consumer, s.proofHash);
    }
}
