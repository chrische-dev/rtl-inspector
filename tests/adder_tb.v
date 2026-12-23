module adder_tb;

    reg [3:0] a;
    reg [3:0] b;
    wire [4:0] sum;
    integer errors = 0;

    adder uut (.a(a), .b(b), .sum(sum));

    initial begin
        a = 2;  b = 3;  #1;
        if (sum != 5) errors = errors + 1;

        a = 15; b = 15; #1;
        if (sum != 30) errors = errors + 1;

        a = 0;  b = 0;  #1;
        if (sum != 0) errors = errors + 1;

        if (errors == 0)
            $display("PASS");
        else
            $display("FAIL: %0d errors", errors);
        $finish;
    end

endmodule