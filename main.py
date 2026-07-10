from database.memory import create_database
from database.profile import create_profile_database
from ui.main_window import App


create_database()
create_profile_database()


app = App()
app.mainloop()