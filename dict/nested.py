studentdetail={
    "student1":{
        "name":"sameer ali"
    },
    "student2":{
        "name":"faris ali"
    },
    "student3":{
        "name":"ali uddin"
    },
    "student4":{
        "name":"faria hussain"
    }
}
# print(studentdetail["student1"]["name"])
# print(studentdetail["student2"]["name"])
# print(studentdetail["student3"]["name"])

pakistanArea={
    "karachi":{
        "country":"pakistan",
        "area":"2600sqft"
    },
    "lahore":{
        "country":"pakistan",
        "area":"6000sqft"
    },
    "islamabad":{
        "country":"pakistan",
        "area":"2500sqft"
    },
    "faisalabad":{
        "country":"pakistan",
        "area":"200sqft"
    },

}
for x,obj in pakistanArea.items():
    print(x,obj["country"])
    