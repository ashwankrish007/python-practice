def total_runs(rows):
    run_total=0
  
    for row in rows:
        try:    
            x=row.split(",")

            run=int(x[1])
           
            run_total+=run
            

        except (IndexError,ValueError):
  
            print(f"Skipped bad row: {repr(row)}")
    return run_total
z=total_runs(["Kohli,82,53", "Rohit,45,38", "Gill,x,15", "Iyer,,20", "Pant"])
print(f"Total runs: {z}")

