from user import User 

def test_user_profile_contains_name():
    # arrange 
    user = User(name="Mujab")

    # act 
    result = user.get_profile()

    # assert
    assert "Mujab" in result

def test_user_profile_empty_name():
    # arrange 
    user = User(name="")

    # act 
    result = user.get_profile()

    # assert 
    assert "User profile is : " in result # should return user profile even with an empty name


    def test_user_profile_long_name():
        # arrange 
        long_name = "A" * 100 # edge case: long name 
        user = User(name=long_name)
        # act 
        result = user.get_profile()
        # assert 
        assert long_name in result 