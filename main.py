def betaReduce(l):

    # Let's say l = ( ( lam x . ( lam y . x ) ) a ) b
    # The result should be a

    lambda_array = l.split(" ")
    bracket_count = 0

    func_baseline = 0
    body_baseline = 0
    func_range = [0, 0]
    body_range = [0, 0]
    appl_range = [0, 0]

    func_query = False
    body_query = False
    appl_query = False

    for index, cell in enumerate(lambda_array):
        """
        This process makes the assumption that the entire lambda statement
        is perfect, separated, and bracketted.
        Given the nature of the project, by the time logic gates are being
        used, they will be hard-coded, but any extra statements added will
        need to follow this assumption.
        """

        match cell:

            case "(":
                # Open brackets will add to the bracket counter
                
                bracket_count += 1

            case ")":
                # Closed brackets will deduct from the bracket counter
                
                bracket_count -= 1

                if func_query and bracket_count == func_baseline-1:
                    func_range[1] = index

                if body_query and bracket_count == body_baseline-1:
                    body_range[1] = index-2

                if func_range[1] != 0 and body_range[1] != 0 and not appl_query:
                    # The function has ended, everything after this UNTIL
                    # the next closed bracket will be the applied expression

                    appl_query = True
                    appl_range[0] = index+1
                    print(f"application is being started after reading index {index}")

                if appl_query and bracket_count == func_baseline-2:
                    appl_range[1] = index-1

            case "lam":
                # Found the start of a lambda function
                #   1. Record the bracket counter as "func_baseline"
                #   2. Consider the statement from now as the current function
                #   3. All other lambdas should be ignored for now

                if not func_query:
                    func_baseline = bracket_count

                    func_query = True
                    func_range[0] = index

            case ".":
                # Found the start of a function body
                #   1. Record the bracket counter as "body_baseline"
                #   2. All other periods should be ignored for now

                if not body_query:
                    body_baseline = bracket_count

                    body_query = True
                    body_range[0] = index+2

            case _:
                continue

    print("func_range:", func_range)
    print("body_range:", body_range)
    print("appl_range:", appl_range)
    print(l)
    print("required func_range: [2, 11]")
    print("required body_range: [6, 9]")
    print("required appl_range: [12, 12]")

    pass

def evaluate(l):
    while True:
        old = l
        new = betaReduce(l)
        if old == new:
            return new
        else:
            old = new

    pass

## -- END OF FUNCTION CODE -- ##

if __name__ == "__main__":

    # statement = input("Enter lambda statement: ")
    # result = evaluate(statement)
    # print(f"Result: {result}")

    # statement = "( ( lam x . ( lam y . x ) ) a ) b"
    statement = "( lam y . a )"
    betaReduce(statement)

    pass