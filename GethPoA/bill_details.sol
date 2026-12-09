// SPDX-License-Identifier: GPL-3.0

pragma solidity >=0.7.0 <0.8.0;

/**
 * @title Storage
 * @dev Store & retrieve value in a variable
 */
contract Medical {
    
    address private owner;
    bool data_migration_allow = false;
    uint vote_count = 0;
    
    function get_data_migration_allow() public view returns (bool){
        return data_migration_allow;
    }
    
    function get_vote_count() public view returns (uint){
        return vote_count;
    }
    
    constructor() {
        owner = msg.sender; // 'msg.sender' is sender of current call, contract deployer for a constructor
    }

    struct bill_details {
        uint t_preg;
        uint t_plas;
        uint t_pres;
        uint t_skin;
        uint t_insulin;
        uint t_bmi;
        uint t_dpf;
        uint t_age;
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
    }
    
    //mapping (address => health_details) hosmap;
    
    //bill_details[] public bill_list;
    
    function set_bill_details(uint _preg, uint _plas, uint _pres, uint _skin, uint _insulin, uint _bmi, uint _dpf, uint _age) public pure{
            bill_details memory bd;
            bd.t_preg = _preg;
            bd.t_plas = _plas;
            bd.t_pres = _pres;
            bd.t_skin = _skin;
            bd.t_insulin = _insulin;
            bd.t_bmi = _bmi;
            bd.t_dpf = _dpf;
            bd.t_age = _age;
            
}
    function set_health_details(uint _preg, uint _plas, uint _pres, uint _skin, uint _insulin, uint _bmi, uint _dpf, uint _age) public pure{
        health_details memory hd;
        hd.preg = _preg;
        hd.plas = _plas;
        hd.pres = _pres;
        hd.skin = _skin;
        hd.insulin = _insulin;
        hd.bmi = _bmi;
        hd.dpf = _dpf;
        hd.age = _age;
    }
    
   struct hospital_mapping {
        address primary_hospital;
        address[] secondary_hospitals;
    }
    
    hospital_mapping[] public hosp_map;
    
    mapping (address => uint) secondary_hospitals_count;
    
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
        
        secondary_hospitals_count[msg.sender] = hospitals.length;

    }
    
    function get_supporting_hospitals() public view returns(address[] memory list){
        
        for(uint i = 0; i < hosp_map.length; i++)
        {
            if (hosp_map[i].primary_hospital == msg.sender)
                return (hosp_map[i].secondary_hospitals);
        }
    }
    
    function get_supporting_hospitals_owner(address hospital) public view returns(address[] memory list){
        
        for(uint i = 0; i < hosp_map.length; i++)
        {
            if (hosp_map[i].primary_hospital == hospital && owner == msg.sender)
                return (hosp_map[i].secondary_hospitals);
        }
    }
      
    mapping(address => bool) voted; // this map will work only for 1 case
    
    // this function will work only for 1 case
    function approve_pending_entries(bool val) public {
        
        if (voted[msg.sender] == false) {
            bool valid_secondary_hospital = false;
            for(uint i = 0; i < hosp_map[0].secondary_hospitals.length; i++)
            {
                if (hosp_map[0].secondary_hospitals[i] == msg.sender)
                    valid_secondary_hospital = true;
            }

            vote_count = vote_count + 1;
            voted[msg.sender] = true;
        
            if(valid_secondary_hospital == true && val == true && vote_count == secondary_hospitals_count[hosp_map[0].primary_hospital]) {
                data_migration_allow = true;
            }    
        }
    }
}