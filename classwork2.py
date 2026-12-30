header=""" BOOK HEAVEN
WELCOME TO OUR STORE.\n"""
book1_title="Python basics"
book1_price=450
book2_title="Data science intro"
book2_price=600
book3_title="Introduction to mysql"
book3_price=700
 
item1="{}\t\t\tRs{}\n".format(book1_title, book1_price)
item2="{}\t\tRs{}\n".format(book2_title, book2_price)
item3="{}\t\tRs{}\n".format(book3_title, book3_price)

total_price=book1_price+book2_price+book3_price
total_line="\nTotal Amount:\t\tRs{}".format(total_price)
message="\nTHANK YOU FOR SHOPPING!"
receipt= header+item1+item2+item3+total_line+message
print(receipt.upper())


