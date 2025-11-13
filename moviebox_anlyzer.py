def calculate_roi(movie_tuple):
   new_list = [] 
   for i in movie_tuple:
      new_list.append((i[0],i[3]/i[2]))
   return new_list
def find_most_profitable_movie(movies):
   highest = 0
   highest_id = ''
   value = calculate_roi(movies)
   for i in value:
      if highest > i[1]:
         highest = i[1]
         highest_id = i[0]
   return [highest_id,highest]
def get_movies_in_genre(movies, genre_name):
   new_list = []
   for i in movies:
      if genre_name == i[1]:
         new_list.append(i[0])
   return new_list
def get_genre_revenue_summary(movies):
   unique_movies = []
   for i in movies:
      if i not in unique_movies:
         unique_movies.append(i)
   revenue = []
   for i in unique_movies:
      value = 0
      for j in movies:
         if i in j:
            value += j[3]
      revenue.append(j)
      value = 0
