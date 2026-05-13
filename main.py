import os
import csv
import pandas

data = []
dir_path = os.path.dirname(os.path.abspath(__file__)) # get the path of the current file

def get_data_from_csv():
    """
        get data from csv file
        :return: list data
    """
    file_path = dir_path + "/2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv"
    return pandas.read_csv(file_path)
def get_unique_primary_fur_colors():
    """
    get unique primary fur colors from file
    :return: list of fur colors
    """
    fur_colors_column = data["Primary Fur Color"].unique()
    return fur_colors_column.dropna().tolist()
def count_squirrels_by_color(list):
    """
    count squirrels by color
    :param list: list of fur colors
    :return: count of squirrels
    """
    count_squirrels = []
    for color in list: # each color
         count_squirrel_by_color = len(data[data["Primary Fur Color"] == color]) # count squirrels by color
         count_squirrels.append(count_squirrel_by_color)

    return count_squirrels
def convert_lists_to_csv(fur_color_list, count_squirrels_color):
    """
    convert lists to csv file
    :param fur_color_list: list of fur colors
    :param count_squirrels_color: list of count squirrels by color
    :return: csv file
    """
    headers = ["Fur Color", "Count"]
    with open("squirrel_count.csv", "w") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)
        for i in range(len(fur_color_list)):
            writer.writerow([fur_color_list[i], count_squirrels_color[i]])


data = get_data_from_csv()
fur_color_list = get_unique_primary_fur_colors()
count_squirrels_color = count_squirrels_by_color(fur_color_list)
convert_lists_to_csv(fur_color_list, count_squirrels_color)