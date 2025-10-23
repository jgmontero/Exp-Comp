#comando para compilar un archivo BSP 

#mpicxx -o <nombre del output> <nombre del archivo cpp o cc> -lbsponmpi



# Compiler Variables
CC=gcc
CCPP=g++


# Flags
CFLAGS= -Wall -Wextra -O5

# Main source file(s)
SOURCES= ./NxN.cpp
# Output binary
BINARY=EXECUTABLE_BINARY_NxN

compile_run_save:
# Compile the main source file(s) into an executable binary
	$(CCPP) -o $(BINARY) $(SOURCES) $(CFLAGS)
	./$(BINARY) > C++_NxN_log.txt
clean: 
# Remove the output binary and any object files
	rm -f $(BINARY)
run:
# Run the executable binary
	./$(BINARY)