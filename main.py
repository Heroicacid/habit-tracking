import requests
from datetime import datetime

pixela_endpoint = "..."
USERNAME = "heroicacid"
TOKEN = "..."
GRAPH_ID = "graph1"

#seemingly you can make up a token key for this API
#it just needs to have the length between 8 and 128 chars.
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

"""user creation: you can comment it out after creation"""
#in the explanations, we don't really care about the response we get from post request but
# only to know whether it was successful or not. here we are basically naming the var as "response"
# response = requests.post(url= pixela_endpoint, json= user_params)
# print(response.text)

"""graph creation: you can comment it out after creation to focus on other parts nad avoid creating more graphs"""
graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

#the request body in the documentations is actually the parameters we need for post request

#goes into the json parameter (basically replaces the params parameter but if you check the docs,
# there are no params for a post request
# graph_config = {
#     "id":"graph1",
#     "name": "Cycling Graph",
#     "unit": "Km",
#     "type": "float",
#     "color": "sora"
# }
#
# #AUTHENTICATION USING HEADER FOR MORE SECURITY
headers = {
    "X-USER-TOKEN": TOKEN
}
# response = requests.post(url= graph_endpoint, json= graph_config, headers= headers)
# print(response.text)

"""posting a pixel"""
pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

# today = datetime(year= 2024, month= 12, day= 31)
today = datetime.now()
# print(today.strftime("%Y%m


#because in the graph_config we gave the type as float, we have to make the quantity
pixel_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many kilometers did you cycle today? ")
}

pixel_response = requests.post(url= pixel_endpoint, json= pixel_data, headers= headers)
print(pixel_response.text)


"""update a pixel"""
pixel_update_endpoint = f"{pixel_endpoint}/{pixel_data["date"]}"

update_config = {
    "quantity": "10.5"
}

# put_response = requests.put(url= pixel_update_endpoint, json= update_config, headers= headers)
# print(put_response.text)

"""delete a pixel"""
#the endpoint is as same as update endpoint
# delete_pixel = requests.delete(url= pixel_update_endpoint, json= update_config, headers= headers)
# print(delete_pixel.text)
