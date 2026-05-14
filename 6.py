for hod in range(100, 334):
    mat = hod * 3
    if len(set(str(hod) + str(mat))) == 6:
        print(f"{hod}+{hod}+{hod}={mat}")
