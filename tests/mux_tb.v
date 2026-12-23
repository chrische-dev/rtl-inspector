module mux_tb;

    reg [3:0] a;
    reg [3:0] b;
    reg sel;
    wire [3:0] out;
    integer errors = 0;

    mux uut (.a(a), .b(b), .sel(sel), .out(out));

    initial begin
        a = 4; b = 9;

        sel = 0; #1;
        if (out != 4) errors = errors + 1;

        sel = 1; #1;
        if (out != 9) errors = errors + 1;

        if (errors == 0)
            $display("PASS");
        else
            $display("FAIL: %0d errors", errors);
        $finish;
    end

endmodule
