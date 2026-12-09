pragma solidity >=0.7.0 <0.8.0;

/**
 * @title Storage
 * @dev Store & retrieve value in a variable
 */
contract Medical {
    
    address private owner;
    
    constructor() public {
        owner = msg.sender; // 'msg.sender' is sender of current call, contract deployer for a constructor
    }

    struct bill_details {
        uint amount;
        /* bill details */
    }
    
    struct health_details {
        uint preg;
        uint plas;
        uint pres;
        uint skin;
        uint insulin;
        uint bmi;
        uint dpf;
        uint age;
        
        /* rest of the values*/
    }
    
    mapping (address => health_details) hosmap;
    
    function set_health_details(address _address, uint _preg, uint _plas, uint _pres, uint _skin, uint _insulin, uint _bmi, uint _dpf, uint _age) public{
        health_details storage health_detail = hosmap[_address];
        
        health_detail.preg = _preg;
        health_detail.plas = _plas;
        health_detail.pres = _pres;
        health_detail.skin = _skin;
        health_detail.insulin = _insulin;
        health_detail.bmi = _bmi;
        health_detail.dpf = _dpf;
        health_detail.age = _age;
        
    }
    
    function get_health_details(address _address) view public returns (uint, uint, uint, uint, uint, uint, uint, uint){
        health_details memory h = hosmap[_address];
        return (
            h.preg, 
            h.plas, 
            h.pres, 
            h.skin, 
            h.insulin, 
            h.bmi, 
            h.dpf, 
            h.age );
    }

    
   struct hospital_mapping {
        address primary_hospital;
        address[] secondary_hospitals;
    }
    
    hospital_mapping[] public hosp_map;
    
    function set_supporting_hospitals(address[] memory hospitals) public {
        
        uint flag = 0;
        for(uint i = 0; i < hospitals.length; i++){
            if(hospitals[i] == msg.sender)
                flag = 1;
        }
        if(flag == 0) {
            hosp_map.push(hospital_mapping({
            primary_hospital: msg.sender,
            secondary_hospitals: hospitals
            }));
        }

    }
    
    function get_supporting_hospitals() public view returns(address[] memory){
        
        for(uint i = 0; i < hosp_map.length; i++)
        {
            if (hosp_map[i].primary_hospital == msg.sender)
                return (hosp_map[i].secondary_hospitals);
        }
    }
    
    function get_supporting_hospitals_owner(address hospital) public view returns(address[] memory){
        
        for(uint i = 0; i < hosp_map.length; i++)
        {
            if (hosp_map[i].primary_hospital == hospital && owner == msg.sender)
                return (hosp_map[i].secondary_hospitals);
        }
    }
}