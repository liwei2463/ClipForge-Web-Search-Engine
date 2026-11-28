from flask import Flask, render_template, request, redirect, url_for
from database import data  # Must upload file (if using Google Colab) [template, static, database.py]!!!!!!

# Merge Sort
def merge_sort(arr, key, reverse=False):
  # Base case: already sorted if only one item
  if len(arr) <= 1: return arr

  # Split the array into two halves
  mid = len(arr) // 2
  left = merge_sort(arr[:mid], key, reverse)
  right = merge_sort(arr[mid:], key, reverse)

  # Merge the sorted halves
  return merge(left, right, key, reverse)

def merge(left, right, key, reverse):
  result = []
  while left and right:
    # Compare items based on key and order (reverse or not)
    if (left[0][key] > right[0][key]) == (not reverse):
      result.append(left.pop(0))  # Take from left
    else:
      result.append(right.pop(0))  # Take from right

  # Append remaining items from whichever list isn't empty
  return result + left + right

# Binary Search
def binary_search(array, key, target):
  left = 0
  right = len(array) - 1  # Set initial search bounds

  while left <= right:
    mid = (left + right) // 2  # Calculate middle index
    mid_val = array[mid][key]  # Get the value for comparison

    if mid_val == target:
      return array[mid]  # Found exact match
    elif mid_val < target:
      left = mid + 1  # Search right half
    else:
      right = mid - 1  # Search left half

  return None  # Target not found

def multi_search(arr, search_keyword, keys=["id", "name", "author"]):
  result = []
  for key in keys:  # Loop through each keys to check any that applied
    sorted_arr = sorted(arr, key=lambda x: str(x.get(key, "")))  # Sort data first before Binary Search
    data = binary_search(sorted_arr, key, search_keyword)
    if data is not None:  # If Binary Search get result,
      result.append(data)  # Add record to results
      break  # Avoid duplicates if match in multiple keys
  return result

app = Flask(__name__)
@app.route("/", methods = ["GET", "POST"])
def search():
  search = None
  matched = []

  sort_key = request.args.get("sort", "key")  # Sorted key to sort ("id", "name", "author", "price")
  sort_order = request.args.get("order", "asc") # Sorting order(ascending/descending) ("asc", "desc")
  try:
    reverse = sort_order == "asc"
    matched = merge_sort(data, sort_key, reverse)  # Call merge_sort() function
    #data.sort(key=lambda x: x[sort_key], reverse=reverse)
  except KeyError:
    matched = data

  if request.method == "POST":
    search = request.form.get("search").strip() # Receive user search input from search bar
    if search:
      search_data = multi_search(data, search)  # Call multi_search() to search from different aspect
      # If results are returned, matched display on html, else no matched to be display
      matched = search_data if search_data else []
    else:
      matched = data
  return render_template("cf-search.html", search=search, results=matched, sort=sort_key, order=sort_order)

if __name__ == "__main__":
  try:
    # Choose one to run !!!!!!
    app.run(debug=True)  # Run python program locally
    
    # from google.colab.output import eval_js
    # print(eval_js("google.colab.kernel.proxyPort(5000)"))
    # app.run(host='0.0.0.0', port=5000)  # For Google Colab
  except Exception as e:
    print("Error:", e)
