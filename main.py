import customtkinter as ctk 

root = ctk.CTk()
root.geometry("600x400")
root.title("t1")
root.configure(fg_color= "#FF6164")

frane_1 = ctk.CTkFrame( root, 
                       fg_color="#FF0E61" ,
                         corner_radius=12)

frame_2 = ctk.CTkFrame( root, 
                       fg_color="#DC6CFF" ,
                         corner_radius=12)


frane_1.pack()
frame_2.pack()

label_1=ctk.CTkLabel(frane_1, text="hello" , font=("Berlin Sans FB Demi" , 32), 
                     text_color="#FFA6CB").pack()

label_1=ctk.CTkLabel(frane_1, text="parsa" , font=("Berlin Sans FB Demi" , 32), 
                     text_color="#FFA6CB").pack()

label_1=ctk.CTkLabel(frane_1, text="and ahora" , font=("Berlin Sans FB Demi" , 32), 
                     text_color="#FFA6CB").pack()
#.........................................................
label_1=ctk.CTkLabel(frame_2, text="hello" , font=("Berlin Sans FB Demi" , 32), 
                     text_color="#C22C2F").pack()

label_1=ctk.CTkLabel(frame_2, text="parsa" , font=("Berlin Sans FB Demi" , 32), 
                     text_color="#C22C2F").pack()

label_1=ctk.CTkLabel(frame_2, text="and ahora" , font=("Berlin Sans FB Demi" , 32), 
                     text_color="#C22C2F").pack()


root.mainloop()
