class UserCreateData:
                
    USER_ALREADY_EXISTS = 'User already exists'
    NOT_ENOUGH_DATA = 'Email, password and name are required fields'

class UserLoginData:
                
    INCORRECT_PASSWORD_OR_EMAIL  = "email or password are incorrect"
    NOT_ENOUGH_DATA = 'Недостаточно данных для входа'
    NOT_EXISTING_COURIER = "Учетная запись не найдена"

class UserUpdateData:
                
    NOT_AUTHORIZATION  = "You should be authorised"
    USER_ALREADY_EXISTS = "User with such email already exists"

class OrderCreateData:
   
   NO_INGREDIENTS = "Ingredient ids must be provided"

class OrderGetOrdersData:
   
   NOT_AUTHORIZATION  = "You should be authorised"
