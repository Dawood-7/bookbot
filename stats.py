def word_count(text):
    words = text.split()
    num_words = len(words)
    print(f"Found {num_words} total words")

def char_count(text):
    lower_text = text.lower()
    char_count_dict = {}

    for char in lower_text:
        if char.isalpha():  # Consider only alphabetic characters
            if char in char_count_dict:
                char_count_dict[char] += 1
            else:
                char_count_dict[char] = 1

    return char_count_dict



def sort_char_count(char_count_dict):

    new_char_count_dict = []
    for key, value in char_count_dict.items():
        new_char_count_dict.append({"char": key, "count": value})
    
    def sort_on(items):
        return items["count"]
    
    return sorted(new_char_count_dict, key=sort_on, reverse=True)
    

   



    
        
    
    

    



# this was my first attempt which is just bad bad bad code. 
# def char_count(text):
#     lower_text = text.lower()
#     char = lower_text.split()

    

#     char_count_dict = {}
#     a_count = 0
#     b_count = 0
#     c_count = 0
#     d_count = 0
#     e_count = 0 
#     f_count = 0
#     g_count = 0
#     h_count = 0
#     i_count = 0
#     j_count = 0
#     k_count = 0
#     l_count = 0
#     m_count = 0
#     n_count = 0
#     o_count = 0
#     p_count = 0
#     q_count = 0
#     r_count = 0
#     s_count = 0
#     t_count = 0
#     u_count = 0
#     v_count = 0
#     w_count = 0
#     x_count = 0
#     y_count = 0
#     z_count = 0

#     for word in char:
#         for c in word:
#             if c == 'a':
#                 a_count += 1
#                 char_count_dict['a'] = a_count
#             elif c == 'b':
#                 b_count += 1
#                 char_count_dict['b'] = b_count
#             elif c == 'c':
#                 c_count += 1
#                 char_count_dict['c'] = c_count
#             elif c == 'd':
#                 d_count += 1
#                 char_count_dict['d'] = d_count
#             elif c == 'e':
#                 e_count += 1
#                 char_count_dict['e'] = e_count
#             elif c == 'f':
#                 f_count += 1
#                 char_count_dict['f'] = f_count
#             elif c == 'g':
#                 g_count += 1
#                 char_count_dict['g'] = g_count
#             elif c == 'h':
#                 h_count += 1
#                 char_count_dict['h'] = h_count
#             elif c == 'i':
#                 i_count += 1
#                 char_count_dict['i'] = i_count
#             elif c == 'j':
#                 j_count += 1
#                 char_count_dict['j'] = j_count
#             elif c == 'k':
#                 k_count += 1
#                 char_count_dict['k'] = k_count
#             elif c == 'l':
#                 l_count += 1
#                 char_count_dict['l'] = l_count
#             elif c == 'm':
#                 m_count += 1
#                 char_count_dict['m'] = m_count
#             elif c == 'n':
#                 n_count += 1
#                 char_count_dict['n'] = n_count
#             elif c == 'o':
#                 o_count += 1
#                 char_count_dict['o'] = o_count
#             elif c == 'p':
#                 p_count += 1
#                 char_count_dict['p'] = p_count
#             elif c == 'q':
#                 q_count += 1
#                 char_count_dict['q'] = q_count
#             elif c == 'r':
#                 r_count += 1
#                 char_count_dict['r'] = r_count
#             elif c == 's':  
#                 s_count += 1
#                 char_count_dict['s'] = s_count
#             elif c == 't':  
#                 t_count += 1
#                 char_count_dict['t'] = t_count
#             elif c == 'u':  
#                 u_count += 1
#                 char_count_dict['u'] = u_count
#             elif c == 'v':  
#                 v_count += 1
#                 char_count_dict['v'] = v_count
#             elif c == 'w':  
#                 w_count += 1
#                 char_count_dict['w'] = w_count
#             elif c == 'x':  
#                 x_count += 1
#                 char_count_dict['x'] = x_count
#             elif c == 'y':  
#                 y_count += 1
#                 char_count_dict['y'] = y_count
#             elif c == 'z':  
#                 z_count += 1
#                 char_count_dict['z'] = z_count    
#     print(char_count_dict)