def betaReduce(lamb):
    """
    A function that performs beta reduction on a given lambda expression.

    :param lamb: The lambda expression to reduce.
    :type lamb: str
    :returns: The beta-reduced lambda expression.
    :rtype: str
    """

    # Test cases:
    # betaReduce("lam x . x") == "lam x . x"
    # betaReduce("( lam x . x ) y") == "y"
    # betaReduce("( lam a . a )") == "( lam a . a )"
    # betaReduce("( lam x . ( lam y . x ) ) a") == "lam y . a"
    # betaReduce("( lam x . x x ) ( lam y . y )") == "( lam y . y ) ( lam y . y )"

    # The plan is as follows:
    # 1. Find a lambda
    # 2. Ignore literally everything until you find a period
    # 3. Look for the end of the body of the function
    # 4. Look for the applied expression
    # 5. Spit out all of the above in the output

    lamb_array = lamb.split(" ")

    bracket_count = 0

    lamb_found = False
    body_found = False
    appl_found = False

    # These are allowed to be -1, if this is the case, it'll be assumed that the thing is not present
    lamb_start, lamb_end = -1, -1
    body_start, body_end = -1, -1
    appl_start, appl_end = -1, -1

    for index, cell in enumerate(lamb_array):
        match cell:
            case "(":
                # Open brackets will add to the bracket counter
                bracket_count += 1

            case ")":
                # Closed brackets will deduct from the bracket counter
                bracket_count -= 1

            case "lam":
                # Found the start of a lambda function

                if not lamb_found:
                    lamb_found = True
                    if bracket_count == 0:
                        lamb_start = index      # The lambda will need to start at the lambda
                    else:
                        lamb_start = index - 1  # The lambda will include the bracket, since there may be an application
                
            case ".":
                # Found the start of a function body

                if not body_found:
                    body_found = True
                    body_start = index + 1      # The body starts after the period

            case _:
                continue

    pass

def evaluate(lamb):
    """
    A function that evaluates a lambda expression by repeatedly applying beta reduction until no further reductions can be made.

    :param lamb: The lambda expression to evaluate.
    :type lamb: str
    :returns: The fully beta-reduced lambda expression.
    :rtype: str
    """

    pass

## -- END OF FUNCTION CODE -- ##

if __name__ == "__main__":
    # statement = "( lam x . ( lam y . x ) ) a"
    # result = betaReduce(statement)

    pass