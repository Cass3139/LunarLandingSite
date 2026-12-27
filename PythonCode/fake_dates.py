import json
import random

def main():
    with open("Data\\calculation_result.json", 'w') as file:

        random_input_dict = {
            "site_file":"Haworth_final_adj_5mpp_slp.tif",
            "lon":"336",
            "lat":"-86.7",
            "year":random.randint(2000,2049),
            "month":random.randint(1,12),
            "day":random.randint(1,28),
            "hour":random.randint(0,23),
        }
        text = json.dumps(random_input_dict)
        file.write(text)



if __name__=="__main__": 
    main()