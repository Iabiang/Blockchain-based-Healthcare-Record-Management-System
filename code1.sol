pragma solidity >=0.4.22 <0.7.0;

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
        /* rest of the values*/
    }
    
    struct list_hospitals {
        address hospital_address;
    }
    
    list_hospitals[] public hosp_list;
    
    function set_supporting_hospitals(address hospital) public {
        hosp_list.push(list_hospitals({
                hospital_address: hospital
            }));
    }
    
    
    function get_supporting_hospitals() public view returns(address[] memory){
        address[] memory hospital_addresses = new address[](hosp_list.length);
        
        for(uint i = 0; i < hosp_list.length; i++)
        {
            hospital_addresses[i] = hosp_list[i].hospital_address;
        
        }
        return (hospital_addresses);
    }
    
   
}